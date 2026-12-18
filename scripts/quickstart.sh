#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="038"
SKILL_SLUG="tax-cit-loss-carryforward-032"
REPO_URL="https://github.com/vbc-official/tax-cit-loss-carryforward-032.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Tờ khai 03/TNDN 5 năm gần nhất" "Số lỗ phát sinh tại chỉ tiêu C1/B12 của các năm T-5, T-4, T-3, T-2, T-1."
  printf '  - %s: %s\n' "Biên bản thanh tra/kiểm tra thuế" "Số lỗ được cơ quan thuế chấp nhận điều chỉnh (nếu năm trước đã có quyết định xử lý)."
  printf '  - %s: %s\n' "Thu nhập chịu thuế năm nay" "Chỉ tiêu C1 dương của hoạt động SXKD và hoạt động chuyển nhượng BĐS (nếu có)."
  printf '  - %s: %s\n' "Phụ lục 03-2/TNDN năm trước" "Số lỗ đã chuyển trong các năm trước để tính ra số lỗ còn lại được chuyển tiếp."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Phụ lục 03-2/TNDN hoàn chỉnh khớp với Chỉ tiêu C3a trên Tờ khai 03/TNDN."
  printf '%s\n' "2. [ ] Bảng theo dõi lịch sử phát sinh và sử dụng lỗ 5 năm (có cột điều chỉnh theo Biên bản thanh tra)."
  printf '%s\n' "3. [ ] Bút toán kiểm tra đối chiếu giữa Lỗ kế toán và Lỗ tính thuế từng năm."
  printf '%s\n' "4. [ ] Xác nhận số lỗ hết hạn 5 năm không còn giá trị chuyển tiếp."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
