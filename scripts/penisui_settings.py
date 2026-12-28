#!/usr/bin/env python3
"""Run from ~/android/lineage:  python3 penisui_settings.py"""
import re, pathlib
root = pathlib.Path("packages/apps/Settings")
xml = root / "res/xml/top_level_settings.xml"
hp = root / "src/com/android/settings/homepage"

order = dict(about_device=-200, network=-190, communal=-185, connected_devices=-180,
    display=-170, sound=-160, notifications=-150, wallpaper=-140,
    apps=-130, battery=-120, storage=-110,
    security=-100, safety_center=-95, privacy=-90, location=-80, emergency=-70, accounts=-60,
    accessibility=-20, system=-10, support=100)
s = xml.read_text()
for k, v in order.items():
    s, n = re.subn(rf'(android:key="top_level_{k}"\s+(?:android:\w+="[^"]*"\s+)*?android:order=")-?\d+',
                   rf'\g<1>{v}', s)
    if n != 1:  # attribute order differs: match within the same tag
        s, n = re.subn(rf'(<[^<>]*top_level_{k}"[^<>]*android:order=")-?\d+', rf'\g<1>{v}', s)
    if n != 1: print("warning: order not set for", k)
xml.write_text(s)

t = hp / "TopLevelSettings.java"
j = t.read_text()
anchor = "recyclerView.setPadding(mPaddingHorizontal, 0, mPaddingHorizontal, 0);"
assert anchor in j, "anchor not found"
if "PenisCards" not in j:
    t.write_text(j.replace(anchor, anchor + "\n        recyclerView.addItemDecoration(new PenisCards(getContext()));"))

(hp / "PenisCards.java").write_text('''package com.android.settings.homepage;

import android.content.Context;
import android.content.res.Configuration;
import android.graphics.*;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ImageView;
import androidx.preference.Preference;
import androidx.preference.PreferenceGroupAdapter;
import androidx.recyclerview.widget.RecyclerView;

/** HyperOS-style cards and icon circles using Material You colors. */
class PenisCards extends RecyclerView.ItemDecoration {
    private final Paint mPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final float mDp;
    private final int mCard;
    private final int[] mTones;

    PenisCards(Context c) {
        mDp = c.getResources().getDisplayMetrics().density;
        boolean night = (c.getResources().getConfiguration().uiMode
                & Configuration.UI_MODE_NIGHT_MASK) == Configuration.UI_MODE_NIGHT_YES;
        mCard = c.getColor(night ? android.R.color.system_neutral1_800
                : android.R.color.system_neutral1_50);
        mTones = new int[] {c.getColor(android.R.color.system_accent1_200),
                c.getColor(android.R.color.system_accent2_200),
                c.getColor(android.R.color.system_accent3_200)};
    }

    private int group(RecyclerView rv, int pos) {
        if (!(rv.getAdapter() instanceof PreferenceGroupAdapter)) return -1;
        PreferenceGroupAdapter a = (PreferenceGroupAdapter) rv.getAdapter();
        if (pos < 0 || pos >= a.getItemCount()) return -1;
        Preference p = a.getItem(pos);
        int o = p.getOrder();
        if (p.getKey() == null || !p.getKey().startsWith("top_level_")) return 5;
        return o <= -200 ? 0 : o <= -180 ? 1 : o <= -140 ? 2 : o <= -110 ? 3 : o <= -60 ? 4 : 5;
    }

    @Override
    public void getItemOffsets(Rect out, View v, RecyclerView rv, RecyclerView.State st) {
        int pos = rv.getChildAdapterPosition(v);
        out.top = (int) ((group(rv, pos) != group(rv, pos - 1) ? 12 : 2) * mDp);
    }

    @Override
    public void onDraw(Canvas canvas, RecyclerView rv, RecyclerView.State st) {
        for (int i = 0; i < rv.getChildCount(); i++) {
            View v = rv.getChildAt(i);
            int pos = rv.getChildAdapterPosition(v);
            int g = group(rv, pos);
            if (g < 0) continue;
            float big = 24 * mDp, small = 4 * mDp;
            float top = g != group(rv, pos - 1) ? big : small;
            float bottom = g != group(rv, pos + 1) ? big : small;
            Path path = new Path();
            path.addRoundRect(new RectF(v.getLeft(), v.getTop(), v.getRight(), v.getBottom()),
                    new float[] {top, top, top, top, bottom, bottom, bottom, bottom},
                    Path.Direction.CW);
            mPaint.setColor(mCard);
            canvas.drawPath(path, mPaint);

            View icon = v.findViewById(android.R.id.icon);
            if (!(icon instanceof ImageView) || icon.getWidth() == 0) continue;
            Rect r = new Rect(0, 0, icon.getWidth(), icon.getHeight());
            ((ViewGroup) v).offsetDescendantRectToMyCoords(icon, r);
            mPaint.setColor(mTones[g % mTones.length]);
            canvas.drawCircle(v.getLeft() + r.exactCenterX(), v.getTop() + r.exactCenterY(),
                    20 * mDp, mPaint);
            ((ImageView) icon).setColorFilter(0xFF14171C);
        }
    }
}
''')
print("patched")
