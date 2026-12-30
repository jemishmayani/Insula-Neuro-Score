package com.insula.neuroscore;

import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.Context;
import android.content.Intent;
import android.content.res.Configuration;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.print.PrintAttributes;
import android.print.PrintManager;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowInsets;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.FrameLayout;
import android.widget.Toast;

import org.json.JSONObject;

import java.io.ByteArrayInputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.io.Reader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.lang.reflect.InvocationHandler;
import java.lang.reflect.Method;
import java.lang.reflect.Proxy;
import java.util.HashMap;
import java.util.Map;

/**
 * Thin native shell. The app UI and all score content are local files served from a private
 * origin (https://app.insula.local/) so pages can fetch JSON content without network access.
 * Content override: a file at <filesDir>/content-override/<path> replaces the bundled
 * assets/content/<path>, so individual score files can be updated without changing app code.
 */
public class MainActivity extends Activity {
    static final String HOST = "app.insula.local";
    static final String ORIGIN = "https://" + HOST + "/";
    /** The only address the app ever contacts, and only when the user taps Check for updates in Settings → About. */
    static final String LATEST_RELEASE = "https://api.github.com/repos/jemishmayani/Insula-Neuro-Score/releases/latest";
    private static final String OPEN_PAGE = "open";   // shortcut intent: the page to open, "#/calculate/s/gcs"
    private WebView web;
    // Android 15+ draws apps edge to edge (behind the status and navigation bars) and ignores bar colours.
    // The WebView sits inside the bars' insets; the frame paints the navigation-bar area and statusBg the
    // status-bar area in the theme colours that applyBars would otherwise give the bars themselves.
    private FrameLayout frame;
    private View statusBg;
    private ValueCallback<Uri[]> fileCallback;   // pending image choice (hospital letterhead in Settings)
    private static final int PICK_IMAGE = 7, SAVE_FILE = 8;
    private String pendingSave;                  // settings backup text waiting for the user to pick where to save it
    private boolean restoreBarsOnResume = false, lastDark = false;

    public class Bridge {
        @JavascriptInterface public void copy(String text) {
            ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
            if (cm != null) cm.setPrimaryClip(ClipData.newPlainText("Insula Neuro Score", text));
        }
        @JavascriptInterface public void share(String text) {
            Intent i = new Intent(Intent.ACTION_SEND);
            i.setType("text/plain");
            i.putExtra(Intent.EXTRA_TEXT, text);
            startActivity(Intent.createChooser(i, "Share result"));
        }
        @JavascriptInterface public void openUrl(String url) {
            if (url == null || !(url.startsWith("https://") || url.startsWith("http://"))) return;
            try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url))); }
            catch (Exception e) { runOnUiThread(new Runnable() { public void run() {
                Toast.makeText(MainActivity.this, "No browser available", Toast.LENGTH_SHORT).show(); }}); }
        }
        /** Prints the current page through Android's print service (Save as PDF or a printer). The page's print
            CSS shows only the A4 sheet the app has just built in memory; nothing is written to storage by the app. */
        @JavascriptInterface public void print(final String title) {
            runOnUiThread(new Runnable() { public void run() {
                PrintManager pm = (PrintManager) getSystemService(Context.PRINT_SERVICE);
                if (pm == null || web == null) return;
                // The WebView's own background shows in the page margins of the printed PDF: make it white while printing
                // (dark theme otherwise prints navy margins). The theme's colour comes back when the app resumes.
                web.setBackgroundColor(Color.WHITE);
                restoreBarsOnResume = true;
                String name = "Insula Neuro Score" + (title == null || title.isEmpty() ? "" : " - " + title);
                pm.print(name, web.createPrintDocumentAdapter(name),
                    new PrintAttributes.Builder().setMediaSize(PrintAttributes.MediaSize.ISO_A4)
                        .setMinMargins(PrintAttributes.Margins.NO_MARGINS).build());   // the page margins come from the sheet's CSS (@page 14 mm)
            }});
        }
        /** A timer has reached a mark while the app is on screen: a clear triple vibration. */
        @JavascriptInterface public void buzz() { TimerBuzz.buzz(getApplicationContext()); }
        /** Times of the coming timer marks (epoch ms, comma separated), so they are felt with the screen off too. */
        @JavascriptInterface public void setTimerMarks(String times) { TimerBuzz.schedule(getApplicationContext(), times); }
        /** A light tick on tab changes and favourites; follows the phone's own touch-vibration setting. */
        @JavascriptInterface public void haptic() {
            runOnUiThread(new Runnable() { public void run() {
                if (web != null) web.performHapticFeedback(android.view.HapticFeedbackConstants.KEYBOARD_TAP);
            }});
        }
        /** Installed version name (from the manifest), shown in Settings → About and compared with the latest release. */
        @JavascriptInterface public String appVersion() {
            try { return getPackageManager().getPackageInfo(getPackageName(), 0).versionName; } catch (Exception e) { return ""; }
        }
        /** Reads the latest release's JSON from GitHub off the UI thread and hands it to the page as
            window.__insUpdate(text, httpStatus); status 0 means no connection. Only LATEST_RELEASE can be read. */
        @JavascriptInterface public void checkUpdate(final String url) {
            if (!LATEST_RELEASE.equals(url)) return;
            new Thread(new Runnable() { public void run() {
                int code = 0; String body = "";
                HttpURLConnection c = null;
                try {
                    c = (HttpURLConnection) new URL(LATEST_RELEASE).openConnection();
                    c.setConnectTimeout(10000); c.setReadTimeout(10000); c.setUseCaches(false);
                    c.setRequestProperty("Accept", "application/vnd.github+json");
                    c.setRequestProperty("User-Agent", "InsulaNeuroScore-Android");
                    code = c.getResponseCode();
                    InputStream in = code >= 400 ? c.getErrorStream() : c.getInputStream();
                    if (in != null) {
                        StringBuilder sb = new StringBuilder(); char[] buf = new char[4096]; int n;
                        Reader r = new InputStreamReader(in, "UTF-8");
                        while ((n = r.read(buf)) > 0 && sb.length() < 512000) sb.append(buf, 0, n);
                        r.close(); body = sb.toString();
                    }
                } catch (Exception e) { code = 0; body = ""; }
                finally { if (c != null) c.disconnect(); }
                final String js = "window.__insUpdate && window.__insUpdate(" + JSONObject.quote(body) + "," + code + ")";
                runOnUiThread(new Runnable() { public void run() { if (web != null) web.evaluateJavascript(js, null); }});
            }}).start();
        }
        /** Settings backup: asks the user where to save the file (system "Save to" picker), then writes the text there
            and calls window.__insSaved(true or false). The app keeps no copy and needs no storage permission. */
        @JavascriptInterface public void saveFile(final String name, final String text) {
            runOnUiThread(new Runnable() { public void run() {
                pendingSave = text;
                Intent i = new Intent(Intent.ACTION_CREATE_DOCUMENT);
                i.addCategory(Intent.CATEGORY_OPENABLE);
                i.setType("application/json");
                i.putExtra(Intent.EXTRA_TITLE, name == null || name.isEmpty() ? "insula-neuro-score-settings.json" : name);
                try { startActivityForResult(i, SAVE_FILE); }
                catch (Exception e) { pendingSave = null; savedResult(false); }
            }});
        }
        /** Long-press shortcuts on the app icon (Android 7.1+): up to four pages, given as [{"id","label","hash"}].
            Only the app's own page addresses are accepted. The API is reached by reflection, as the app compiles against an older platform. */
        @JavascriptInterface public void setShortcuts(final String json) {
            if (Build.VERSION.SDK_INT < 25) return;
            try {
                org.json.JSONArray a = new org.json.JSONArray(json);
                java.util.ArrayList<Object> list = new java.util.ArrayList<Object>();
                Class<?> builder = Class.forName("android.content.pm.ShortcutInfo$Builder");
                for (int i = 0; i < a.length() && list.size() < 4; i++) {
                    JSONObject o = a.getJSONObject(i);
                    String hash = o.getString("hash"), label = o.getString("label");
                    if (!hash.matches("#/[a-z0-9/-]{1,80}") || label.isEmpty()) continue;
                    Intent in = new Intent(Intent.ACTION_VIEW, null, MainActivity.this, MainActivity.class);
                    in.putExtra(OPEN_PAGE, hash);
                    in.setFlags(Intent.FLAG_ACTIVITY_CLEAR_TOP | Intent.FLAG_ACTIVITY_SINGLE_TOP);
                    Object b = builder.getConstructor(Context.class, String.class).newInstance(MainActivity.this, o.getString("id"));
                    builder.getMethod("setShortLabel", CharSequence.class).invoke(b, label);
                    builder.getMethod("setIcon", android.graphics.drawable.Icon.class).invoke(b, android.graphics.drawable.Icon.createWithResource(MainActivity.this, R.mipmap.ic_launcher));
                    builder.getMethod("setRank", int.class).invoke(b, list.size());
                    builder.getMethod("setIntent", Intent.class).invoke(b, in);
                    list.add(builder.getMethod("build").invoke(b));
                }
                Object sm = getSystemService("shortcut");
                if (sm != null) sm.getClass().getMethod("setDynamicShortcuts", java.util.List.class).invoke(sm, list);
            } catch (Exception ignored) { }   // a launcher without shortcuts, or too many changes at once: the old set stays
        }
        @JavascriptInterface public void setSystemBars(final boolean dark) {
            runOnUiThread(new Runnable() { public void run() { applyBars(dark); }});
        }
    }

    private void applyBars(boolean dark) {
        lastDark = dark;
        Window w = getWindow();
        // Status bar matches the navy header band (light icons in both themes); navigation bar matches the page.
        int c = Color.parseColor(dark ? "#18263A" : "#F3F6FA");
        w.setStatusBarColor(Color.parseColor(dark ? "#1E4A7C" : "#123C69"));
        w.setNavigationBarColor(c);
        int flags = 0;
        if (!dark && Build.VERSION.SDK_INT >= 26) flags |= 0x00000010; // SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR
        w.getDecorView().setSystemUiVisibility(flags);
        if (web != null) web.setBackgroundColor(c);
        if (frame != null) frame.setBackgroundColor(c);
        if (statusBg != null) statusBg.setBackgroundColor(Color.parseColor(dark ? "#1E4A7C" : "#123C69"));
    }

    /** Left, top, right and bottom insets of the system bars, display cutout and keyboard (Android 11+ API, by reflection
        because the app compiles against an older platform). Falls back to the system-window insets. */
    private static int[] barInsets(WindowInsets in) {
        try {
            Class<?> type = Class.forName("android.view.WindowInsets$Type");
            int mask = (Integer) type.getMethod("systemBars").invoke(null) | (Integer) type.getMethod("ime").invoke(null)
                     | (Integer) type.getMethod("displayCutout").invoke(null);
            Object i = WindowInsets.class.getMethod("getInsets", int.class).invoke(in, mask);
            Class<?> c = i.getClass();
            return new int[] { c.getField("left").getInt(i), c.getField("top").getInt(i), c.getField("right").getInt(i), c.getField("bottom").getInt(i) };
        } catch (Exception e) {
            return new int[] { in.getSystemWindowInsetLeft(), in.getSystemWindowInsetTop(), in.getSystemWindowInsetRight(), in.getSystemWindowInsetBottom() };
        }
    }

    private void fitInsideBars() {
        frame.setOnApplyWindowInsetsListener(new View.OnApplyWindowInsetsListener() {
            public WindowInsets onApplyWindowInsets(View v, WindowInsets in) {
                int[] b = barInsets(in);
                FrameLayout.LayoutParams wl = (FrameLayout.LayoutParams) web.getLayoutParams();
                wl.setMargins(b[0], b[1], b[2], b[3]);   // the bottom inset includes the keyboard, so pages resize as with adjustResize
                web.setLayoutParams(wl);
                FrameLayout.LayoutParams sl = (FrameLayout.LayoutParams) statusBg.getLayoutParams();
                sl.height = b[1];
                statusBg.setLayoutParams(sl);
                return in.consumeSystemWindowInsets();
            }
        });
        // Keep the 3-button navigation bar the page colour rather than a translucent scrim.
        try { Window.class.getMethod("setNavigationBarContrastEnforced", boolean.class).invoke(getWindow(), false); } catch (Exception ignored) { }
    }

    /** Android 16 no longer calls onBackPressed for apps that target it: back arrives through an OnBackInvokedCallback
        (Android 13+ API, registered by reflection). Older versions keep using onBackPressed below. */
    private void registerBack() {
        try {
            Class<?> cb = Class.forName("android.window.OnBackInvokedCallback");
            Class<?> disp = Class.forName("android.window.OnBackInvokedDispatcher");
            Object callback = Proxy.newProxyInstance(cb.getClassLoader(), new Class<?>[] { cb }, new InvocationHandler() {
                public Object invoke(Object proxy, Method m, Object[] args) {
                    String n = m.getName();
                    if (n.equals("onBackInvoked")) { goBack(); return null; }
                    if (n.equals("hashCode")) return System.identityHashCode(proxy);
                    if (n.equals("equals")) return proxy == args[0];
                    if (n.equals("toString")) return "InsulaBack";
                    return null;
                }
            });
            Object dispatcher = Activity.class.getMethod("getOnBackInvokedDispatcher").invoke(this);
            disp.getMethod("registerOnBackInvokedCallback", int.class, cb).invoke(dispatcher, 0, callback);   // PRIORITY_DEFAULT
        } catch (Exception ignored) { }
    }

    /** Back: the page closes its own sheet or screen first; otherwise the app leaves as the system would. */
    private void goBack() {
        if (web == null) { leave(); return; }
        web.evaluateJavascript("window.handleBack ? window.handleBack() : false", new ValueCallback<String>() {
            public void onReceiveValue(String handled) { if (!"true".equals(handled)) leave(); }
        });
    }
    private void leave() {
        if (Build.VERSION.SDK_INT < 36) { MainActivity.super.onBackPressed(); return; }
        if (isTaskRoot()) moveTaskToBack(true); else finish();   // Android 12+ keeps a root activity alive on back
    }

    private boolean systemDark() {
        return (getResources().getConfiguration().uiMode & Configuration.UI_MODE_NIGHT_MASK) == Configuration.UI_MODE_NIGHT_YES;
    }

    private static String mime(String path) {
        if (path.endsWith(".html")) return "text/html";
        if (path.endsWith(".js")) return "application/javascript";
        if (path.endsWith(".css")) return "text/css";
        if (path.endsWith(".json")) return "application/json";
        if (path.endsWith(".woff2")) return "font/woff2";
        if (path.endsWith(".png")) return "image/png";
        if (path.endsWith(".svg")) return "image/svg+xml";
        return "application/octet-stream";
    }

    private WebResourceResponse serve(Uri uri) {
        String path = uri.getPath();
        if (path == null || path.equals("/") || path.isEmpty()) path = "/index.html";
        path = path.substring(1);
        if (path.contains("..")) return notFound();
        Map<String, String> headers = new HashMap<String, String>();
        headers.put("Cache-Control", "no-cache");
        try {
            InputStream in = null;
            if (path.startsWith("content/")) {
                File f = new File(new File(getFilesDir(), "content-override"), path.substring("content/".length()));
                if (f.isFile()) in = new FileInputStream(f);
            }
            if (in == null) in = getAssets().open(path);
            return new WebResourceResponse(mime(path), "utf-8", 200, "OK", headers, in);
        } catch (Exception e) {
            return notFound();
        }
    }
    private WebResourceResponse notFound() {
        return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", new HashMap<String, String>(),
                new ByteArrayInputStream(new byte[0]));
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        web = new WebView(this);
        applyBars(systemDark());
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(true);   // lets the page read an image the user picks (hospital letterhead); pages are local only
        s.setSupportZoom(false);
        s.setTextZoom(Math.round(getResources().getConfiguration().fontScale * 100)); // honour system text size
        web.addJavascriptInterface(new Bridge(), "Android");
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest req) {
                Uri u = req.getUrl();
                if (HOST.equals(u.getHost())) return serve(u);
                return notFound(); // offline-first: no other network requests
            }
            @Override public boolean shouldOverrideUrlLoading(WebView view, String url) {
                Uri u = Uri.parse(url);
                if (HOST.equals(u.getHost())) return false;
                new Bridge().openUrl(url);
                return true;
            }
        });
        web.setWebChromeClient(new WebChromeClient() {
            @Override public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
                if (fileCallback != null) fileCallback.onReceiveValue(null);
                fileCallback = callback;
                Intent pick = new Intent(Intent.ACTION_GET_CONTENT);
                pick.addCategory(Intent.CATEGORY_OPENABLE);
                boolean json = false;
                String[] accept = params == null ? null : params.getAcceptTypes();
                if (accept != null) for (String a : accept) if (a != null && a.contains("json")) json = true;
                if (json) {   // settings backup file (Settings, History and data); some pickers do not know the JSON type, so allow text too
                    pick.setType("*/*");
                    pick.putExtra(Intent.EXTRA_MIME_TYPES, new String[] { "application/json", "text/plain", "application/octet-stream" });
                } else pick.setType("image/*");
                try { startActivityForResult(Intent.createChooser(pick, json ? "Choose the settings file" : "Choose the hospital header"), PICK_IMAGE); }
                catch (Exception e) { fileCallback = null; callback.onReceiveValue(null); return false; }
                return true;
            }
        });
        frame = new FrameLayout(this);
        statusBg = new View(this);
        frame.addView(web, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
        frame.addView(statusBg, new FrameLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, 0, Gravity.TOP));
        applyBars(lastDark);
        if (Build.VERSION.SDK_INT >= 35) fitInsideBars();
        if (Build.VERSION.SDK_INT >= 36) registerBack();
        setContentView(frame);
        if (savedInstanceState != null) web.restoreState(savedInstanceState);
        else web.loadUrl(ORIGIN + "index.html" + page(getIntent()));
    }

    private static String page(Intent i) {
        String h = i == null ? null : i.getStringExtra(OPEN_PAGE);
        return h != null && h.matches("#/[a-z0-9/-]{1,80}") ? h : "";
    }
    /** A shortcut tapped while the app is already open: go to its page. */
    @Override protected void onNewIntent(Intent i) {
        super.onNewIntent(i);
        String h = page(i);
        if (web != null && !h.isEmpty()) web.evaluateJavascript("location.hash=" + JSONObject.quote(h), null);
    }

    private void savedResult(final boolean ok) {
        runOnUiThread(new Runnable() { public void run() { if (web != null) web.evaluateJavascript("window.__insSaved && window.__insSaved(" + ok + ")", null); }});
    }

    @Override protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode == SAVE_FILE) {
            final String text = pendingSave; pendingSave = null;
            final Uri uri = resultCode == RESULT_OK && data != null ? data.getData() : null;
            if (text == null || uri == null) { savedResult(false); return; }
            new Thread(new Runnable() { public void run() {
                boolean ok = false;
                try {
                    OutputStream out = getContentResolver().openOutputStream(uri, "wt");
                    if (out != null) { out.write(text.getBytes("UTF-8")); out.close(); ok = true; }
                } catch (Exception e) { ok = false; }
                savedResult(ok);
            }}).start();
            return;
        }
        if (requestCode != PICK_IMAGE || fileCallback == null) return;
        fileCallback.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(resultCode, data));
        fileCallback = null;
    }

    @Override protected void onResume() {
        super.onResume();
        TimerBuzz.onScreen = true;
        if (web != null) web.onResume();
        if (restoreBarsOnResume && web != null) { restoreBarsOnResume = false; applyBars(lastDark); }
    }

    // Pause animations in the background to save battery, but not while the print dialog is up
    // (the page must keep laying out the sheet that is being printed).
    @Override protected void onPause() {
        super.onPause();
        TimerBuzz.onScreen = false;
        if (web != null && !restoreBarsOnResume) web.onPause();
    }

    @Override protected void onDestroy() {
        if (web != null) { web.stopLoading(); web.removeJavascriptInterface("Android"); web.destroy(); web = null; }
        super.onDestroy();
    }

    @Override protected void onSaveInstanceState(Bundle out) { super.onSaveInstanceState(out); if (web != null) web.saveState(out); }

    @Override
    public void onConfigurationChanged(Configuration c) {
        super.onConfigurationChanged(c);
        if (web == null) return;
        web.getSettings().setTextZoom(Math.round(c.fontScale * 100));
        web.evaluateJavascript("window.dispatchEvent(new Event('ins-config'))", null);
    }

    @Override
    public void onBackPressed() { goBack(); }   // Android 15 and older
}
