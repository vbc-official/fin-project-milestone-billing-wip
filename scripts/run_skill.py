#!/usr/bin/env python3
"""Python runner and input validator for fin-project-milestone-billing-wip."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "248",
  "slug": "fin-project-milestone-billing-wip",
  "title": "Kiểm soát dòng tiền dự án theo mốc nghiệm thu và dở dang (WIP)",
  "description": "Quản trị tài chính và dòng tiền cho doanh nghiệp làm theo dự án (Xây lắp, Cơ điện, Thiết kế nội thất, Gia công phần mềm/SI) thông qua kiểm soát chi phí dở dang (WIP), lập hóa đơn theo mốc nghiệm thu (Milestone Billing) và tránh âm dòng tiền dự án.",
  "category": "Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Hợp đồng & Dự toán ngân sách dự án",
      "detail": "Giá trị hợp đồng, lịch tạm ứng, các mốc nghiệm thu thanh toán (Milestones), tỷ lệ giữ lại bảo hành (Retention 5-10%) và tổng dự toán chi phí."
    },
    {
      "field": "Chi phí thực tế phát sinh (Actual Cost)",
      "detail": "Chi phí vật tư, nhân công trực tiếp, máy thi công, thầu phụ đã tập hợp cho từng mã dự án (TK 154)."
    },
    {
      "field": "Báo cáo tiến độ thực tế (% Completion)",
      "detail": "Tỷ lệ hoàn thành khối lượng công việc thực tế được xác nhận bởi Quản lý dự án/Kỹ sư."
    },
    {
      "field": "Lịch sử xuất hóa đơn & Thu tiền",
      "detail": "Tổng giá trị đã nghiệm thu, đã xuất hóa đơn GTGT và tiền thực thu từ chủ đầu tư."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Thiết lập Mã dự án (Project Code) và Ngân sách gốc (Cost Baseline)",
      "actions": [
        "Cấp mã theo dõi riêng cho từng hợp đồng/dự án ngay từ lúc ký để hạch toán tách bạch toàn bộ chi phí vật tư, nhân công, thầu phụ.",
        "Khóa Bảng dự toán chi phí gốc (Target Budget) làm chuẩn đối chiếu biến động chi phí trong suốt quá trình thi công."
      ]
    },
    {
      "stepTitle": "Thiết kế cấu trúc thanh toán theo mốc (Milestone Billing) tối ưu dòng tiền",
      "actions": [
        "Đàm phán lịch thanh toán giúp dòng tiền dự án dương hoặc trung tính: Tạm ứng ký hợp đồng (20-30%), thanh toán theo mốc hoàn thành vật tư/lắp đặt, giảm tỷ lệ giữ lại bảo hành (hoặc thay bằng Bảo lãnh bảo hành ngân hàng).",
        "Đồng bộ điều khoản thanh toán với thầu phụ (Back-to-back Payment) để không phải ứng vốn quá nhiều."
      ]
    },
    {
      "stepTitle": "Lập Báo cáo Dự án dở dang (WIP Report) hàng tháng",
      "actions": [
        "Tính Doanh thu ước tính theo tiến độ (% Hoàn thành = Chi phí thực tế / Tổng chi phí ước tính mới nhất) và so sánh với Số tiền đã xuất hóa đơn.",
        "Phân tách rõ trạng thái từng dự án: Under-billed (đã làm nhiều nhưng chưa nghiệm thu xuất hóa đơn -> nguy cơ kẹt dòng tiền) và Over-billed (đã thu tiền trước tiến độ)."
      ]
    },
    {
      "stepTitle": "Kiểm soát phát sinh ngoài hợp đồng (Variation Orders - VO)",
      "actions": [
        "Bắt buộc lập Phụ lục/Xác nhận khối lượng phát sinh (VO) có chữ ký chủ đầu tư TRƯỚC khi thi công phần việc ngoài phạm vi.",
        "Cập nhật ngay các VO đã duyệt vào Tổng giá trị hợp đồng và Dự toán chi phí để tính lại biên lợi nhuận dự kiến."
      ]
    },
    {
      "stepTitle": "Đo lường Lợi nhuận dự kiến khi hoàn thành (EAC) và Quyết toán",
      "actions": [
        "Tính Chi phí ước tính khi hoàn thành (EAC = Chi phí đã chi + Chi phí còn lại để hoàn tất) để cảnh báo sớm nguy cơ vượt dự toán (Cost Overrun).",
        "Theo dõi sát hạn thu hồi khoản tiền giữ lại bảo hành (Retention) sau khi hết thời gian bảo hành 12-24 tháng."
      ]
    }
  ],
  "rules": [
    "% Hoàn thành (Cost-to-Cost) = Chi phí thực tế lũy kế / Tổng chi phí dự kiến khi hoàn thành (EAC).",
    "Doanh thu ghi nhận lũy kế = % Hoàn thành x Tổng giá trị hợp đồng đã điều chỉnh VO.",
    "Under-billing (Tài sản dở dang chưa xuất HĐ) = Doanh thu ghi nhận lũy kế - Tổng giá trị đã xuất hóa đơn (nếu > 0).",
    "Over-billing (Người mua trả trước theo tiến độ) = Tổng giá trị đã xuất hóa đơn - Doanh thu ghi nhận lũy kế (nếu > 0)."
  ],
  "pitfalls": [
    "Thi công phần phát sinh (VO) theo lời hứa miệng của chủ đầu tư rồi đến lúc quyết toán bị từ chối thanh toán, mất trắng chi phí.",
    "Để tỷ lệ Under-billing (làm xong không chịu làm hồ sơ nghiệm thu xuất hóa đơn) kéo dài nhiều tháng làm tắc nghẽn dòng tiền toàn công ty.",
    "Không theo dõi khoản tiền giữ lại bảo hành 5-10% (Retention) dẫn đến bỏ quên không đòi khi hết hạn bảo hành."
  ],
  "checklist": [
    "Bảng Báo cáo Dự án dở dang (Monthly WIP Schedule) cho toàn bộ dự án đang chạy.",
    "Biểu đồ Dòng tiền từng dự án (Project Cash Flow Curve) theo dõi trạng thái Tự tài trợ vs Âm vốn.",
    "Quy trình kiểm soát Phát sinh ngoài hợp đồng (Variation Order Control).",
    "Sổ theo dõi hạn nghiệm thu mốc (Milestone Tracker) và hạn thu hồi tiền giữ lại bảo hành (Retention Tracker)."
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
