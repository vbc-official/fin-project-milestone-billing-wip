import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
