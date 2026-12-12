# Bằng chứng Langfuse Cloud

Các mục dưới đây được đọc trực tiếp từ Observations API v2 và Scores API v3. Cả 9 trace đã được chia sẻ công khai. Từng link đã được mở bằng phiên trình duyệt mới không đăng nhập để kiểm tra nội dung và chụp ảnh.

## CP1 · Example 1

Trace ID: `fc75fd3997e52a489f10c8b3c4b9fc9c`. [Mở trace công khai](https://us.cloud.langfuse.com/project/cmxkhq3ic047aad0e7m79j4hz/traces/fc75fd3997e52a489f10c8b3c4b9fc9c). [Ảnh Langfuse](langfuse-cp1-tool.png).

- `CHAIN` · `invocation [hello_app]`
- `AGENT` · `agent_run [hello_agent]`
- `GENERATION` · `call_llm` · usageDetails=`{'input': 42, 'output': 10, 'total': 52}`, totalCost=`3.76e-05`
- `TOOL` · `say_hello`
- `GENERATION` · `call_llm` · usageDetails=`{'input': 69, 'output': 12, 'total': 81}`, totalCost=`5.07e-05`

## CP1 · Example 2

Trace ID: `852cf899ec999fa0946adb3f53091065`. [Mở trace công khai](https://us.cloud.langfuse.com/project/cmxkhq3ic047aad0e7m79j4hz/traces/852cf899ec999fa0946adb3f53091065). [Ảnh Langfuse](langfuse-cp1-named.png).

- `CHAIN` · `invocation [hello_app]` · tags=`['google-adk', 'cookbook']`, example=`named-trace`
- `AGENT` · `agent_run [hello_agent]` · tags=`['google-adk', 'cookbook']`, example=`named-trace`
- `GENERATION` · `call_llm` · usageDetails=`{'input': 42, 'output': 10, 'total': 52}`, totalCost=`3.76e-05`, tags=`['google-adk', 'cookbook']`, example=`named-trace`
- `TOOL` · `say_hello` · tags=`['google-adk', 'cookbook']`, example=`named-trace`
- `GENERATION` · `call_llm` · usageDetails=`{'input': 69, 'output': 12, 'total': 81}`, totalCost=`5.07e-05`, tags=`['google-adk', 'cookbook']`, example=`named-trace`

## CP1 · Example 3

Trace ID: `24475a1880d576f60dfaef589cdfb1cc`. [Mở trace công khai](https://us.cloud.langfuse.com/project/cmxkhq3ic047aad0e7m79j4hz/traces/24475a1880d576f60dfaef589cdfb1cc). [Ảnh Langfuse](langfuse-cp1-workflow.png).

- `CHAIN` · `invocation [hello_app]` · tags=`['google-adk', 'multi-agent']`
- `CHAIN` · `invoke_workflow research_pipeline` · tags=`['google-adk', 'multi-agent']`
- `AGENT` · `agent_run [researcher]` · tags=`['google-adk', 'multi-agent']`
- `GENERATION` · `call_llm` · usageDetails=`{'input': 20, 'output': 49, 'total': 69}`, totalCost=`0.0001285`, tags=`['google-adk', 'multi-agent']`
- `AGENT` · `agent_run [writer]` · tags=`['google-adk', 'multi-agent']`
- `GENERATION` · `call_llm` · usageDetails=`{'input': 111, 'output': 40, 'total': 151}`, totalCost=`0.0001333`, tags=`['google-adk', 'multi-agent']`

## CP1 · Example 4

Trace ID: `96a44a64beed58087b5e092d35bbe139`. [Mở trace công khai](https://us.cloud.langfuse.com/project/cmxkhq3ic047aad0e7m79j4hz/traces/96a44a64beed58087b5e092d35bbe139). [Ảnh Langfuse](langfuse-cp1-score.png).

- `SPAN` · `adk-request`
- `CHAIN` · `invocation [hello_app]`
- `AGENT` · `agent_run [hello_agent]`
- `GENERATION` · `call_llm` · usageDetails=`{'input': 42, 'output': 10, 'total': 52}`, totalCost=`3.76e-05`
- `TOOL` · `say_hello`
- `GENERATION` · `call_llm` · usageDetails=`{'input': 69, 'output': 12, 'total': 81}`, totalCost=`5.07e-05`

## CP2 · v1 T006

Trace ID: `7b381eb83f491553b079b567113dd573`. [Mở trace công khai](https://us.cloud.langfuse.com/project/cmxkhq3ic047aad0e7m79j4hz/traces/7b381eb83f491553b079b567113dd573). [Ảnh Langfuse](langfuse-cp2-v1-t006.png).

- `GENERATION` · `triage` · version=`v1-417e8368`, usageDetails=`{'input': 178, 'output': 61, 'total': 239}`, totalCost=`6.33e-05`, tags=`['day26', 'eval-main', 'logix-mini']`, latency_ms_simulated=`790.9`, finish_reason=`stop`

## CP2 · v1 T008

Trace ID: `df6401923179e01bd5d8124415dcbaaf`. [Mở trace công khai](https://us.cloud.langfuse.com/project/cmxkhq3ic047aad0e7m79j4hz/traces/df6401923179e01bd5d8124415dcbaaf). [Ảnh Langfuse](langfuse-cp2-v1-t008.png).

- `GENERATION` · `triage` · version=`v1-417e8368`, usageDetails=`{'input': 178, 'output': 63, 'total': 241}`, totalCost=`6.45e-05`, tags=`['day26', 'eval-main', 'logix-mini']`, latency_ms_simulated=`979.2`, finish_reason=`stop`
- `TOOL` · `lookup_order` · version=`v1-417e8368`, tags=`['day26', 'eval-main', 'logix-mini']`

## CP4 · v2 T006

Trace ID: `c6dbd6e46de0f84fc8d649c1377cef21`. [Mở trace công khai](https://us.cloud.langfuse.com/project/cmxkhq3ic047aad0e7m79j4hz/traces/c6dbd6e46de0f84fc8d649c1377cef21). [Ảnh Langfuse](langfuse-cp4-v2-t006.png).

- `GENERATION` · `triage` · version=`v2-fbbc822d`, usageDetails=`{'input': 234, 'output': 62, 'total': 296}`, totalCost=`7.23e-05`, tags=`['day26', 'eval-main', 'logix-mini']`, latency_ms_simulated=`819.3`, finish_reason=`stop`

## CP5 · v3 T006

Trace ID: `89cef3e3117a78d733d55260738b1feb`. [Mở trace công khai](https://us.cloud.langfuse.com/project/cmxkhq3ic047aad0e7m79j4hz/traces/89cef3e3117a78d733d55260738b1feb). [Ảnh Langfuse](langfuse-cp5-v3-t006.png).

- `GENERATION` · `triage` · version=`cand-8cfd1a7d`, usageDetails=`{'input': 234, 'output': 62, 'total': 296}`, totalCost=`0.001205`, tags=`['day26', 'candidate', 'logix-pro']`, latency_ms_simulated=`1652.1`, finish_reason=`stop`

## CP5 · v3 T008

Trace ID: `672544256172610b329d3a52108d3d0b`. [Mở trace công khai](https://us.cloud.langfuse.com/project/cmxkhq3ic047aad0e7m79j4hz/traces/672544256172610b329d3a52108d3d0b). [Ảnh Langfuse](langfuse-cp5-v3-t008.png).

- `GENERATION` · `triage` · version=`cand-8cfd1a7d`, usageDetails=`{'input': 234, 'output': 63, 'total': 297}`, totalCost=`0.001215`, tags=`['day26', 'candidate', 'logix-pro']`, latency_ms_simulated=`1837.4`, finish_reason=`stop`
- `TOOL` · `lookup_order` · version=`cand-8cfd1a7d`, tags=`['day26', 'candidate', 'logix-pro']`

## Score CP1

Trace `96a44a64beed58087b5e092d35bbe139` có score `user-feedback` = `1` (`NUMERIC`). Comment: “The answer was helpful.”.
