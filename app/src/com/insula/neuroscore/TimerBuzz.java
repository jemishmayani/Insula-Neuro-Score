package com.insula.neuroscore;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.media.AudioAttributes;
import android.os.Vibrator;

/**
 * Vibrates when a running timer reaches its next mark, also with the screen off or the app in the background.
 * The page sends the times of the coming marks (numbers only, no names). One alarm is set at a time: the earliest.
 * While the app is on screen the page asks for the vibration itself, so the receiver stays quiet.
 */
public class TimerBuzz extends BroadcastReceiver {
    static volatile boolean onScreen = false;
    private static final long[] PATTERN = { 0, 450, 180, 450, 180, 700 };
    private static final String PREFS = "timer-marks", KEY = "times";

    static void buzz(Context c) {
        try {
            Vibrator v = (Vibrator) c.getSystemService(Context.VIBRATOR_SERVICE);
            if (v == null || !v.hasVibrator()) return;
            // alarm use: works in the background and when touch vibration is switched off
            v.vibrate(PATTERN, -1, new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_ALARM).build());
        } catch (Exception e) { /* no vibrator, or not allowed: the mark is still shown on the page */ }
    }

    /** times: epoch milliseconds separated by commas, in any order; empty clears. */
    static void schedule(Context c, String times) {
        long now = System.currentTimeMillis(), next = Long.MAX_VALUE;
        StringBuilder keep = new StringBuilder();
        for (String t : (times == null ? "" : times).split(",")) {
            try {
                long at = Long.parseLong(t.trim());
                if (at <= now + 200) continue;
                keep.append(keep.length() > 0 ? "," : "").append(at);
                if (at < next) next = at;
            } catch (NumberFormatException e) { /* skip */ }
        }
        SharedPreferences p = c.getSharedPreferences(PREFS, Context.MODE_PRIVATE);
        p.edit().putString(KEY, keep.toString()).apply();
        AlarmManager am = (AlarmManager) c.getSystemService(Context.ALARM_SERVICE);
        if (am == null) return;
        PendingIntent pi = PendingIntent.getBroadcast(c, 1, new Intent(c, TimerBuzz.class), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        am.cancel(pi);
        if (next == Long.MAX_VALUE) return;
        try { am.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, next, pi); }
        catch (SecurityException e) { am.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, next, pi); }   // exact alarms switched off by the user
    }

    @Override public void onReceive(Context c, Intent i) {
        if (!onScreen) buzz(c);
        schedule(c, c.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString(KEY, ""));
    }
}
