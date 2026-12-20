# Hậu xử lý bản TO: cắt chóp vụn, tính lịch dừng, ẩn màu lõi, ghi 3MF và chạy toàn bộ kiểm tra.
# Lưu ý: chạy trên parts3.pkl vừa ra từ fix56 (sau khi chạy, parts3.pkl là bản đã ẩn màu).
set -e
export SCALE=1.5
cp parts3.pkl parts3_fix56.pkl && python3 tools/toptrim.py parts3_fix56.pkl parts3_prehide.pkl > qc/toptrim.txt
PARTS=parts3_prehide.pkl python3 tools/sched.py write > qc/sched.txt
PARTS=parts3_prehide.pkl python3 tools/audit2.py > /dev/null; cp audit_slices.pkl audit_slices_prehide.pkl
python3 tools/hidecol.py parts3_prehide.pkl audit_slices_prehide.pkl parts3.pkl > qc/hide.txt
export PARTS=parts3.pkl
python3 tools/audit2.py > /dev/null
python3 tools/write3mf2.py out_big.3mf ${THUMB1:-../final6/plate_1.png} ${THUMB2:-../final6/plate_2.png} | tail -n 1
python3 tools/rb_check.py out_big.3mf > qc/rb.txt; tail -n 1 qc/rb.txt
rm -rf ver && mkdir ver && python3 tools/verify.py out_big.3mf ver > qc/verify.txt 2>&1
SIMDIR=ver python3 tools/simlayers2.py > qc/sim.txt; grep "Plate\|ALL\|PROB" qc/sim.txt
python3 tools/audit1.py > qc/a1.txt 2>&1; echo "watertight $(grep -c 'wt=True' qc/a1.txt)"
python3 tools/audit3.py > qc/a3.txt 2>&1; python3 tools/audit7.py > qc/a7.txt 2>&1; python3 tools/audit8.py > qc/a8.txt 2>&1; python3 tools/audit_lock.py > qc/lock.txt 2>&1
python3 tools/timeest.py > qc/time.txt
echo POST_DONE
