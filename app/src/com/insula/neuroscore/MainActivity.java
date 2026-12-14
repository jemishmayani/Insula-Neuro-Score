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
import android.view.View;
import android.view.Window;
import android.webkit.JavascriptInterface;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Toast;

import java.io.ByteArrayInputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.InputStream;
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
    private WebView web;
    private ValueCallback<Uri[]> fileCallback;   // pending image choice (hospital letterhead in Settings)
    private static final int PICK_IMAGE = 7;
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
                pick.setType("image/*");
                try { startActivityForResult(Intent.createChooser(pick, "Choose the hospital header"), PICK_IMAGE); }
                catch (Exception e) { fileCallback = null; callback.onReceiveValue(null); return false; }
                return true;
            }
        });
        setContentView(web);
        if (savedInstanceState != null) web.restoreState(savedInstanceState);
        else web.loadUrl(ORIGIN + "index.html");
    }

    @Override protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        super.onActivityResult(requestCode, resultCode, data);
        if (requestCode != PICK_IMAGE || fileCallback == null) return;
        fileCallback.onReceiveValue(WebChromeClient.FileChooserParams.parseResult(resultCode, data));
        fileCallback = null;
    }

    @Override protected void onResume() {
        super.onResume();
        if (web != null) web.onResume();
        if (restoreBarsOnResume && web != null) { restoreBarsOnResume = false; applyBars(lastDark); }
    }

    // Pause animations in the background to save battery, but not while the print dialog is up
    // (the page must keep laying out the sheet that is being printed).
    @Override protected void onPause() {
        super.onPause();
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
    public void onBackPressed() {
        if (web == null) { super.onBackPressed(); return; }
        web.evaluateJavascript("window.handleBack ? window.handleBack() : false", new ValueCallback<String>() {
            public void onReceiveValue(String handled) {
                if (!"true".equals(handled)) MainActivity.super.onBackPressed();
            }
        });
    }
}
