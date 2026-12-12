# Báo cáo cá nhân Day26 — Ngô Duy Khánh · 2A202603870

## 1. Thông tin

- MSSV: `2A202603870`.
- Repository: [K5 Track2 Day26](https://github.com/dkhanhdev/K5-Track2-DAY26-NgoDuyKhanh-2A202603870-LLMOps-AgentOps-Release-Observability).
- Môi trường: Windows, Python 3.12.
- Dataset chính: `ds-4409a426d7` (20 ticket). Dataset cao điểm của phiên eval: `ds-7dd84ab289` (20 ticket).

## 2. CP1 — Trace agent ADK

`hello_agent` được yêu cầu gọi `say_hello` trước khi phản hồi. Example 2 gắn tên `hello-agent-request`, hai tag `google-adk` và `cookbook`, cùng metadata `example=named-trace`. Trong Example 3, `researcher` lưu kết quả vào `research_notes` để `writer` tóm tắt. Example 4 giữ chung một trace ID giữa observation `adk-request` và score `user-feedback` kiểu NUMERIC có giá trị 1.

`runner.run()` chạy agent trên luồng nền, nên ngữ cảnh OpenTelemetry của khối `propagate_attributes` không đến được các span ADK. `runner.run_async()` chạy trong ngữ cảnh async hiện tại để span nhận tên, tag và metadata. [Tài liệu tích hợp Google ADK của Langfuse](https://langfuse.com/integrations/frameworks/google-adk).

Script chạy hết với `gemini-3.5-flash-lite`. Các trace đã được đọc lại từ Langfuse Cloud:

| Ví dụ | Trace ID | Bằng chứng đã xác nhận |
|---|---|---|
| 1 | `fc75fd3997e52a489f10c8b3c4b9fc9c` | Có span tool `say_hello` |
| 2 | `852cf899ec999fa0946adb3f53091065` | Tên, hai tag và metadata đúng yêu cầu |
| 3 | `24475a1880d576f60dfaef589cdfb1cc` | Có span `researcher`, `writer` và token input/output của từng lần gọi |
| 4 | `96a44a64beed58087b5e092d35bbe139` | `adk-request` có score `user-feedback` bằng 1, kiểu `NUMERIC`, đúng comment |

[Log CP1](../../submission/evidence/cp1-local.log) · [Observation, score và link trace Langfuse](../../submission/evidence/langfuse-traces.md).

## 3. CP2 — Release unit và baseline

Digest v1 là `sha256:417e8368e80dc27a`. Digest băm SHA-256 trên JSON chuẩn hóa của `model`, `params`, `prompt` và `tools`, rồi lấy 16 ký tự hex đầu. Bốn trường đó quyết định hành vi. Các trường mô tả như `description` và `commit_message` được bỏ qua. [Registry](../../release/registry.json).

Baseline đạt score 73,33%, category 90%, priority 75%, escalate 55%, JSON hợp lệ 100%, lỗi tool 0%, p95 1082,3 ms và chi phí 0,000064 USD/ticket. `escalate` yếu nhất với 9/20 ticket sai. Hai ví dụ từ report local là T006 và T008. Cả hai trả `escalate=true` trong khi nhãn chuẩn là `false`. Trace T006 là `7b381eb83f491553b079b567113dd573` và T008 là `df6401923179e01bd5d8124415dcbaaf`. Hai trace đều mang version `v1-417e8368`. [Report baseline](../../submission/reports/eval-v1-417e8368.json) · [Bằng chứng Langfuse](../../submission/evidence/langfuse-traces.md).

Thử trên bản sao riêng của v1 đã đăng ký: sửa temperature từ 0,2 thành 0,3 tạo digest `sha256:f749318531a3be89`, và CLI từ chối tải production vì digest lệch registry. Nhờ vậy version đã ghi trong audit luôn xác định được chính xác bundle đã chạy. [Log kiểm chứng](../../submission/evidence/local-verification.log).

## 4. CP3 — Eval gate

- `python src/run.py gate --baseline submission/reports/eval-v1-417e8368.json --candidate submission/reports/eval-v1-limit10.json` trả `INCONCLUSIVE` (mã thoát 2) vì candidate có 10 ticket, dưới mức 15. [Log CP3 mẫu nhỏ](../../submission/evidence/cp3-limit10.log).
- `python src/run.py gate --baseline submission/reports/eval-v1-417e8368.json --candidate submission/reports/eval-v1-temp-18b58de1.json` trả `FAIL` (mã thoát 1). Bản scratch tăng temperature từ 0,2 lên 1,3. Tỷ lệ JSON hợp lệ còn 80% so với mức tối thiểu 95%, score giảm 33,33 điểm phần trăm so với mức cho phép 2 điểm. Ba check còn lại đạt. [Log CP3 temperature](../../submission/evidence/cp3-temperature.log).

`INCONCLUSIVE` yêu cầu bổ sung bằng chứng rồi chạy lại. `FAIL` nghĩa là dữ liệu đủ để xác định ít nhất một vi phạm policy. Cả hai đều dừng đường phát hành thông thường. `score_drop` dùng production làm chuẩn để phát hiện mất chất lượng so với bản đang phục vụ trên cùng bộ ticket, kể cả khi score mới vẫn vượt một ngưỡng cố định.

## 5. CP4 — Candidate và phát hành

v2 (`sha256:fbbc822d68930e5b`) giữ model `logix-mini` và bổ sung điều kiện chuyển cấp cho rủi ro an toàn, nghi gian lận hoặc sự cố nghiêm trọng cần người phụ trách. Trên T006, v2 sửa kết quả `escalate` từ `true` thành `false`, khớp nhãn chuẩn. [Bundle v2](../../release/bundles/v2.yaml) · [Report candidate](../../submission/reports/rel-257e492663-candidate.json).

| Metric | v1 | v2 |
|---|---:|---:|
| Score | 73,33% | 81,67% |
| Category | 90% | 90% |
| Priority | 75% | 75% |
| Escalate | 55% | 80% |
| JSON hợp lệ | 100% | 100% |
| Lỗi tool | 0% | 0% |
| p95 latency | 1082,3 ms | khoảng 1105 ms |
| Chi phí mỗi ticket | 0,000064 USD | 0,000073 USD |

p95 tăng 2,07% (tỷ lệ 1,0207, dưới giới hạn 1,3). Chi phí tăng 14,06% (tỷ lệ 1,1406, dưới giới hạn 2,0). [Gate v2](../../submission/reports/rel-257e492663-gate.json).

Lần chạy `--judge-timeout 0.3` chỉ chấm 14/20 ticket mỗi phía (coverage 70%, yêu cầu 90%). Audit ghi `paused`, mã `rel-9a6bf827ee`, và nhãn production vẫn ở v1. Lần chấm đủ đi qua gate, audit ghi `promoted`, mã `rel-257e492663`, chuyển production sang v2. [Gate lần pause](../../submission/reports/rel-9a6bf827ee-gate.json) · [Audit](../../release/audit_log.jsonl).

Lệnh CI local cho v2 trả mã 0. Đối chiếu cùng ticket T006 trên Langfuse: v1 `7b381eb83f491553b079b567113dd573`, v2 `c6dbd6e46de0f84fc8d649c1377cef21`. PR #1 đã merge. Sau khi merge, chạy workflow thủ công trên commit của nhánh release/v2 cho kết quả PASS so với baseline v1. [PR v2](https://github.com/dkhanhdev/K5-Track2-DAY26-NgoDuyKhanh-2A202603870-LLMOps-AgentOps-Release-Observability/pull/1) · [Run GitHub Actions](https://github.com/dkhanhdev/K5-Track2-DAY26-NgoDuyKhanh-2A202603870-LLMOps-AgentOps-Release-Observability/actions/runs/48989658280) · [Ảnh PR](../../submission/evidence/cp4-pr-green.png) · [Ảnh run](../../submission/evidence/cp4-ci-green.png). [Log CI local](../../submission/evidence/cp4-ci-local.log) · [Bằng chứng Langfuse](../../submission/evidence/langfuse-traces.md).

## 6. CP5 — Báo cáo sự cố hotfix

Timeline diễn tập ngày 12/12/2026, giờ Việt Nam (UTC+7).

| Thời gian | Sự kiện | Release ID |
|---|---|---|
| 21:12:49 | Promote v2 làm baseline cho hotfix | `rel-257e492663` |
| Sau promote v2 | `make-fault` sinh v3, digest `sha256:8cfd1a7dc19e3eee` | |
| 21:12:55 | Gate chặn v3, production giữ v2 | `rel-dd518ade53` |
| 21:13:02 | Override diễn tập và đánh giá lại production; p95 và chi phí lặp lại kết quả v3 | `rel-8526732452` |
| 21:13:09 | Rollback về v2 | `rel-25184ebb1f` |

[Audit](../../release/audit_log.jsonl) · [Log sinh hotfix](../../submission/evidence/cp5-make-fault.log) · [Eval production sau override](../../submission/reports/eval-v3-hotfix-8cfd1a7d.json).

Diff cho thấy hotfix chỉ đổi trường pinned `model` từ `logix-mini` sang `logix-pro`. Mô phỏng trên cùng 20 ticket cho score tăng từ 81,67% lên 93,33%, đồng thời p95 tăng từ khoảng 1105 lên 1938 ms và chi phí tăng từ 0,000073 lên 0,001215 USD/ticket. `p95_latency_ratio=1.7544` vượt trần 1,3 và `cost_ratio=16.6438` vượt trần 2,0. [Diff](../../submission/evidence/cp5-diff.log) · [Gate lần chặn](../../submission/reports/rel-dd518ade53-gate.json).

| Ticket | Latency v2 → v3 | Chi phí v2 → v3 (USD) |
|---|---:|---:|
| T006 | 819,3 → 1652,1 ms | 0,0000723 → 0,001205 |
| T008 | 1001,6 → 1837,4 ms | 0,0000729 → 0,001215 |

Trace ứng viên v3 của T006 là `89cef3e3117a78d733d55260738b1feb` và T008 là `672544256172610b329d3a52108d3d0b`. Cả hai mang version `cand-8cfd1a7d`; eval production sau override mang version `v3-8cfd1a7d`. [Bằng chứng Langfuse](../../submission/evidence/langfuse-traces.md). [Baseline ngay trước sự cố](../../submission/reports/rel-dd518ade53-baseline.json) · [Candidate hotfix](../../submission/reports/rel-dd518ade53-candidate.json).

Nếu chỉ giữ hai ngưỡng tuyệt đối đang có trong policy, v3 sẽ qua vì JSON hợp lệ 100% (tối thiểu 95%) và lỗi tool 0% (tối đa 5%). Hồi quy nằm ở chi phí và độ trễ, được bắt bởi hai check tương đối. Nên giữ hai check này và yêu cầu review ngân sách/latency khi trường `model` thay đổi.

Override dùng `emergency-promotion-v1` với ticket `INC-202603870` và lý do “Diễn tập ngoại lệ theo yêu cầu Sales trong lab”. Trong vận hành, đường override cần người có thẩm quyền duyệt, lý do và ticket, ngưỡng theo dõi trong thời gian ngoại lệ, và version đích để rollback.

Lệnh rollback có đồng bộ Langfuse:

```powershell
python src/run.py rollback --to-version 2 --reason "Khôi phục v2 sau khi xác nhận hồi quy trong diễn tập" --ticket INC-202603870
```

Lệnh mất khoảng 2,20 giây, gồm khởi động Python và đồng bộ nhãn Langfuse. Registry dời nhãn về bundle v2 đã đăng ký nên bỏ qua build, eval và deploy lại. Eval sau rollback cho lại score 81,67% và p95 khoảng 1105 ms. [Log rollback](../../submission/evidence/cp5-rollback.log) · [Eval sau rollback](../../submission/reports/eval-v2-fbbc822d.json).

Lệnh CI local của v3 trả mã 1. PR #2 đang mở. Workflow chạy thủ công trên commit hotfix trả FAIL vì p95_latency_ratio = 1,7544 và cost_ratio = 16,6438. Trạng thái commit trên mỗi PR dẫn tới run tương ứng. [PR hotfix](https://github.com/dkhanhdev/K5-Track2-DAY26-NgoDuyKhanh-2A202603870-LLMOps-AgentOps-Release-Observability/pull/2) · [Run GitHub Actions](https://github.com/dkhanhdev/K5-Track2-DAY26-NgoDuyKhanh-2A202603870-LLMOps-AgentOps-Release-Observability/actions/runs/48989742265) · [Ảnh PR](../../submission/evidence/cp5-pr-red.png) · [Ảnh run](../../submission/evidence/cp5-ci-red.png). [Log CI local](../../submission/evidence/cp5-ci-local.log).

## 7. Bonus

**B1.** Hai test kiểm tra session cũ không đổi cohort khi tăng tỷ lệ từ 5% lên 50%, và abort chỉ đưa session mới về stable trong khi trả danh sách session canary hiện hữu theo thứ tự để drain. Hash chỉ cố định bucket. Khi đổi ngưỡng, một bucket cũ vẫn có thể vượt từ stable sang canary nếu router tính lại từng lượt. Lưu assignment đến lúc đóng session bảo toàn cohort. [Test canary](../../tests/test_my_canary.py).

**B2.** PSI = 0,5825 (`drift`). Tỷ trọng `giao_tre` tăng từ 30% lên 57,5% khi so 20 ticket thường với toàn bộ 40 ticket cao điểm. Trong lần eval trên 20 ticket cao điểm theo MSSV, cùng v2 có score 75% thay vì 81,67%, category 75% thay vì 90%, priority 65% thay vì 75%, và JSON hợp lệ 90% thay vì 100%. Đặt mức theo dõi từ PSI 0,10. Với PSI trên 0,20, mở cảnh báo nếu lặp ở hai cửa sổ liên tiếp đủ mẫu và kiểm tra cùng metric chất lượng trước khi quyết định hành động. [Log PSI](../../submission/evidence/b2-drift.log) · [Report peak](../../submission/reports/eval-v2-peak.json).

## 8. Khó khăn và cách xử lý

Langfuse trả `401` khi dùng URL EU với project vùng US. Chuyển `LANGFUSE_BASE_URL` sang `https://us.cloud.langfuse.com` xác thực thành công. Lần chạy CP1 với model mặc định gặp `429` do giới hạn 5 lượt/phút. Chuyển sang `gemini-3.5-flash-lite` và chạy hết cả bốn ví dụ. Đã chạy lại 14 report eval có trace để đối chiếu từng kết quả ticket, 4 gate và 5 bản ghi audit. [Log CP1](../../submission/evidence/cp1-local.log) · [Log đối chiếu](../../submission/evidence/local-verification.log).

## 9. Tự đánh giá

CP1 có bốn trace thật và score đã xác nhận. CP2–CP5 có các report khớp khi chạy lại, kết quả gate, audit và trace đối chiếu. B1 có hai test, B2 có log PSI và report peak. Bằng chứng Langfuse hiện gồm bản đọc qua API và link trong project. Đã lưu ảnh và link kết quả GitHub cho hai PR. Người chấm có thể mở [9 trace công khai và ảnh giao diện Langfuse](../../submission/evidence/langfuse-traces.md). Còn bước nộp link repo trên LMS.

Tình huống hotfix cho thấy chất lượng phân loại, độ trễ và chi phí có thể dịch chuyển theo các hướng khác nhau. Bản v3 đạt score cao nhất nhưng không đáp ứng giới hạn vận hành của policy.

## 10. Tài liệu tham khảo

- [Yêu cầu checkpoint Day26](../../CHECKPOINTS.md).
- [Tài liệu tích hợp Google ADK của Langfuse](https://langfuse.com/integrations/frameworks/google-adk).
- Dùng ChatGPT/Codex để hỗ trợ triển khai, chạy kiểm thử, đối chiếu report và soạn bản nháp từ kết quả local.
