# Dựng lại bản TO ×1,5 (nhánh big). Chạy từ thư mục làm việc có tools/ và assembled2.pkl.
# Cần khoảng 11 GB RAM, khoảng 15 phút. Sau đó chạy tools/big_post.sh.
set -e
mkdir -p qc
export SCALE=1.5
python3 tools/build_bambu2.py > qc/build.log 2>&1
BELT_Z=20.35 BASEP=parts2.pkl python3 tools/fix56.py > qc/fix56.log 2>&1
echo DONE
