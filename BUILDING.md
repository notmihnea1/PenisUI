# Building PenisUI

## 1. Initialize LineageOS 21 Source

    mkdir -p ~/android/lineage && cd ~/android/lineage
    repo init -u https://github.com/LineageOS/android.git -b lineage-21.0 --git-lfs

## 2. Add Local Manifest

Copy `manifest/lavender.xml` (or `manifest/penisui-1.1.3-pinned.xml` for an exact 1.1.3 rebuild) into `.repo/local_manifests/` and sync:

    mkdir -p .repo/local_manifests
    cp /path/to/PenisUI/manifest/lavender.xml .repo/local_manifests/
    repo sync -c --no-clone-bundle --optimized-fetch --prune -j$(nproc)

## 3. Apply Patches, Branding, and Settings Cards

From `~/android/lineage`:

    git -C build/release apply /path/to/PenisUI/patches/build_release.patch
    git -C device/xiaomi/lavender apply /path/to/PenisUI/patches/device_xiaomi_lavender.patch
    git -C packages/apps/TvSettings apply /path/to/PenisUI/patches/packages_apps_TvSettings.patch
    git -C vendor/lineage apply /path/to/PenisUI/patches/vendor_lineage.patch

    bash /path/to/PenisUI/scripts/apply_branding.sh
    python3 /path/to/PenisUI/scripts/penisui_settings.py

## 4. Compile

    source build/envsetup.sh
    breakfast lavender
    brunch lavender
