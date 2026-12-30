package com.android.settings.homepage;

import android.content.Context;
import android.content.res.Configuration;
import android.graphics.Canvas;
import android.graphics.Paint;
import android.graphics.Path;
import android.graphics.Rect;
import android.graphics.RectF;
import android.view.View;
import android.view.ViewGroup;
import android.widget.ImageView;
import androidx.preference.Preference;
import androidx.preference.PreferenceGroupAdapter;
import androidx.recyclerview.widget.RecyclerView;

/** HyperOS-style cards and icon circles using Material You colors. */
class PenisCards extends RecyclerView.ItemDecoration {
    private final Paint mPaint = new Paint(Paint.ANTI_ALIAS_FLAG);
    private final Path mPath = new Path();
    private final RectF mRect = new RectF();
    private final float mDp;

    PenisCards(Context c) {
        mDp = c.getResources().getDisplayMetrics().density;
    }

    private boolean isNight(Context c) {
        return (c.getResources().getConfiguration().uiMode
                & Configuration.UI_MODE_NIGHT_MASK) == Configuration.UI_MODE_NIGHT_YES;
    }

    private int group(RecyclerView rv, int pos) {
        if (pos == RecyclerView.NO_POSITION) return -1;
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
        if (pos == RecyclerView.NO_POSITION) {
            out.set(0, 0, 0, 0);
            return;
        }
        int prevGroup = pos > 0 ? group(rv, pos - 1) : -1;
        out.top = (int) ((group(rv, pos) != prevGroup ? 12 : 2) * mDp);
    }

    @Override
    public void onDraw(Canvas canvas, RecyclerView rv, RecyclerView.State st) {
        Context c = rv.getContext();
        boolean night = isNight(c);
        int cardColor = c.getColor(night
                ? android.R.color.system_neutral1_800
                : android.R.color.system_neutral1_50);
        int[] tones = new int[] {
                c.getColor(android.R.color.system_accent1_200),
                c.getColor(android.R.color.system_accent2_200),
                c.getColor(android.R.color.system_accent3_200)
        };

        float big = 24 * mDp;
        float small = 4 * mDp;
        RecyclerView.Adapter adapter = rv.getAdapter();
        int itemCount = adapter != null ? adapter.getItemCount() : 0;

        for (int i = 0; i < rv.getChildCount(); i++) {
            View v = rv.getChildAt(i);
            int pos = rv.getChildAdapterPosition(v);
            int g = group(rv, pos);
            if (g < 0) continue;

            int prevGroup = pos > 0 ? group(rv, pos - 1) : -1;
            int nextGroup = pos + 1 < itemCount ? group(rv, pos + 1) : -1;
            float top = g != prevGroup ? big : small;
            float bottom = g != nextGroup ? big : small;

            mRect.set(v.getLeft(), v.getTop(), v.getRight(), v.getBottom());
            mPath.reset();
            mPath.addRoundRect(mRect,
                    new float[] {top, top, top, top, bottom, bottom, bottom, bottom},
                    Path.Direction.CW);
            mPaint.setColor(cardColor);
            canvas.drawPath(mPath, mPaint);

            View icon = v.findViewById(android.R.id.icon);
            if (!(icon instanceof ImageView) || icon.getWidth() == 0 || !(v instanceof ViewGroup)) {
                continue;
            }
            Rect r = new Rect(0, 0, icon.getWidth(), icon.getHeight());
            ((ViewGroup) v).offsetDescendantRectToMyCoords(icon, r);
            mPaint.setColor(tones[g % tones.length]);
            canvas.drawCircle(v.getLeft() + r.exactCenterX(), v.getTop() + r.exactCenterY(),
                    20 * mDp, mPaint);
            ((ImageView) icon).setColorFilter(0xFF14171C);
        }
    }
}
