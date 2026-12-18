#!/usr/bin/env python3
"""Python runner and input validator for tax-cit-loss-carryforward-032."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "038",
  "slug": "tax-cit-loss-carryforward-032",
  "title": "Kết chuyển lỗ 5 năm liên tục và lập Phụ lục 03-2/TNDN",
  "description": "Theo dõi chính xác số lỗ tính thuế phát sinh qua các năm, kiểm soát thời hiệu kết chuyển lỗ tối đa 5 năm liên tục và lập Phụ lục 03-2/TNDN đúng nguyên tắc FIFO trên Tờ khai quyết toán 03/TNDN.",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Tờ khai 03/TNDN 5 năm gần nhất",
      "detail": "Số lỗ phát sinh tại chỉ tiêu C1/B12 của các năm T-5, T-4, T-3, T-2, T-1."
    },
    {
      "field": "Biên bản thanh tra/kiểm tra thuế",
      "detail": "Số lỗ được cơ quan thuế chấp nhận điều chỉnh (nếu năm trước đã có quyết định xử lý)."
    },
    {
      "field": "Thu nhập chịu thuế năm nay",
      "detail": "Chỉ tiêu C1 dương của hoạt động SXKD và hoạt động chuyển nhượng BĐS (nếu có)."
    },
    {
      "field": "Phụ lục 03-2/TNDN năm trước",
      "detail": "Số lỗ đã chuyển trong các năm trước để tính ra số lỗ còn lại được chuyển tiếp."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Tổng hợp số lỗ gốc và số lỗ sau thanh tra (nếu có)",
      "actions": [
        "Lấy số lỗ tính thuế (không lấy lỗ kế toán trên BCTC) từ các tờ khai 03/TNDN trong vòng 5 năm liền kề trước năm quyết toán.",
        "Nếu có Quyết định xử lý sau thanh tra/kiểm tra làm giảm lỗ hoặc tăng thu nhập, cập nhật ngay số lỗ thực tế còn lại theo Biên bản thanh tra."
      ]
    },
    {
      "stepTitle": "Loại bỏ số lỗ đã quá thời hiệu 5 năm",
      "actions": [
        "Kiểm tra năm phát sinh lỗ: ví dụ quyết toán năm 2026 chỉ được chuyển lỗ tối đa từ năm 2021 trở lại đây; số lỗ năm 2020 còn dư sẽ hết hiệu lực.",
        "Đảm bảo nguyên tắc chuyển toàn bộ và liên tục số lỗ vào thu nhập chịu thuế của các năm có lãi tiếp theo."
      ]
    },
    {
      "stepTitle": "Áp dụng nguyên tắc FIFO (nhập trước xuất trước) trên Phụ lục 03-2/TNDN",
      "actions": [
        "Ưu tiên chuyển hết số lỗ của năm cũ nhất (ví dụ 2021) trước khi chuyển tiếp lỗ của năm 2022, 2023...",
        "Tổng số lỗ chuyển vào năm nay không được vượt quá Thu nhập chịu thuế sau khi trừ thu nhập miễn thuế (Chỉ tiêu C1 - C2)."
      ]
    },
    {
      "stepTitle": "Xử lý bù trừ lỗ giữa hoạt động BĐS và SXKD thông thường",
      "actions": [
        "Thực hiện bù trừ lỗ của hoạt động chuyển nhượng BĐS vào lãi của hoạt động SXKD theo quy định của Luật 67/2025 (kiểm tra điều kiện bù trừ một chiều/hai chiều hiện hành).",
        "Không gộp chung lỗ hoạt động được ưu đãi và không được ưu đãi sai nguyên tắc."
      ]
    },
    {
      "stepTitle": "Đối chiếu khớp Phụ lục 03-2/TNDN với Chỉ tiêu C3a trên 03/TNDN",
      "actions": [
        "Kiểm tra cột 'Số lỗ còn được chuyển sang các kỳ tính thuế sau' để theo dõi cho năm 2027.",
        "Lưu bảng theo dõi lỗ lũy kế nhiều năm vào hồ sơ quyết toán thuế."
      ]
    }
  ],
  "rules": [
    "Số lỗ được chuyển tối đa trong năm = Thu nhập chịu thuế (C1) - Thu nhập miễn thuế (C2) (nếu dương).",
    "Thời hiệu chuyển lỗ: Tối đa 05 năm liên tục kể từ năm tiếp sau năm phát sinh lỗ.",
    "Số lỗ còn lại cuối kỳ = Số lỗ phát sinh ban đầu (hoặc sau thanh tra) - Lũy kế số lỗ đã chuyển các năm trước - Số lỗ chuyển kỳ này."
  ],
  "pitfalls": [
    "Lấy nhầm 'Lỗ kế toán sau thuế' trên Báo cáo KQKD (TK 421) để chuyển lỗ thay vì 'Lỗ tính thuế' trên tờ khai 03/TNDN (đã loại chi phí B4).",
    "Quên cập nhật số lỗ bị giảm trừ sau khi có Biên bản thanh tra thuế, dẫn đến chuyển lỗ quá số thực tế còn lại.",
    "Giữ lại lỗ của năm cũ để 'để dành' sang năm sau khi năm nay đã có lãi (vi phạm nguyên tắc chuyển toàn bộ và liên tục)."
  ],
  "checklist": [
    "Phụ lục 03-2/TNDN hoàn chỉnh khớp với Chỉ tiêu C3a trên Tờ khai 03/TNDN.",
    "Bảng theo dõi lịch sử phát sinh và sử dụng lỗ 5 năm (có cột điều chỉnh theo Biên bản thanh tra).",
    "Bút toán kiểm tra đối chiếu giữa Lỗ kế toán và Lỗ tính thuế từng năm.",
    "Xác nhận số lỗ hết hạn 5 năm không còn giá trị chuyển tiếp."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
