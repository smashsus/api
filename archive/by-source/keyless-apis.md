# keyless-apis local snapshot — all entries

Source: catalog/sources/keyless-apis.json

79 entries.

| Name | Category | Endpoint | Example | Notes |
|---|---|---|---|---|
| Pollinations (Classic) | llm | GET /{prompt} ; POST /openai ; GET /models | openai-fast (aliases: openai, gpt-oss-20b) | Anonymous: 1 reply/45s/IP, ~100/day, 16k input chars, 1500 output tokens; global hash cache; legacy host may deprecate; gen.pollinations.ai/new v1 needs key |
| Kilo AI Gateway (current) | llm | GET /models ; POST /chat/completions | kilo-auto/free ; liquid/lfm-3-1.7b:free ; nvidia/nemotron-3.5-lightning:free ; … | ~200 req/hour/IP shared across free models; ':free' IDs plus kilo-auto/free and openrouter/free; upstream may log/train on prompts; catalog rotates |
| Kilo AI Gateway (legacy host) | llm | POST /chat/completions ; GET /models (also /api/gateway/chat/completions on api.kilo.ai) | kilo-auto/free ; stealth/glyph-cluster | Legacy host still returned 200 on 2026-12-19 for kilo-auto/free and stealth/glyph-cluster; same 200 req/hour/IP anonymous pool; new ai-gateway.kilo.ai is primary |
| OVHcloud AI Endpoints | llm | GET /models ; POST /chat/completions ; POST /embeddings ; POST /images/generations ; POST /audio/transcriptions | gpt-oss-120b ; Mistral-Small-3.2-24B-Instruct-2506 ; Qwen3.8-27B ; Qwen3.5-397B… | Anonymous 2 req/min per IP per model (strict, can cool down ~49 min after burst); EU-hosted; vendor says zero data retention; also SDXL image, Whisper STT, Riva TTS, clef-flash decision, embeddings bge-m3/Qwen3-Embeddin… |
| AI Horde (OpenAI-compatible) | llm | GET /models ; POST /chat/completions | koboldcpp/Llama-3.2-1B-Instruct (any currently online model from /models) | Volunteer GPU cluster; anonymous has lowest queue priority; dynamic input 4k-16k / output 512-4k token caps; 5 concurrent/IP; unvalidated extra params such as top_k/logit_bias give 400 |
| LLM7.io | llm | GET /models ; POST /chat/completions | default ; gpt-oss:20b ; codestral-latest ; mistral-Nemo-Instruct-2407 ; minimax… | Only tier=turbo models usable anonymously; pro models 401; very tight per-IP concurrency -> 429 quickly (gpt-oss:20b returned 200, codestral/mistral-Nemo hit concurrency 429); prompts collected for research/training aft… |
| Free.ai (undocumented anonymous lane) | llm | GET /models ; POST /chat/completions | mistral ; qwen7b ; qwen3-8b ; qwen-coder ; qwen3-coder ; qwen-vl ; qwen25-vl ; … | Aliases all returned Qwen/Qwen3-30B-A3B-Instruct in model field; undocumented anonymous path, can disappear; /models is {"models":[...],"total":492} not OpenAI list format; /embeddings/TTS/image need key; logs prompts 1… |
| BlockRun Free Lane | llm | GET /models ; POST /chat/completions | nvidia/nemotron-3.5-lightning ; nvidia/nemotron-3.5-bolt ; nvidia/nemotron-3-ul… | 9 zero-priced models in catalog; per-IP 10 req/min and 100 req/hour; busy requested model silently auto-falls back to another free model (x-fallback-model header); may train on prompts |
| APIsFreeLLM | llm | GET /models ; POST /chat/completions ; GET /ask?q={prompt} (plain text) | free-ai | Mirror https://api.llmfreeapikey.com/v1 also 200; self-hosted ~35B uncensored Qwen3.5/3.6-35B-A3B-style MoE, 32k ctx, 16k max output; 1 req/s (burst 3), 2 concurrent, 10,000 req/day or 10M tokens/day per IP, UTC reset; … |
| ChatJimmy / CJ2API | llm | GET /models ; POST /chat/completions | llama3.1-8B | Community Cloudflare Worker in front of Taalas ChatJimmy ASIC (very fast, small quantized 8B); 6,144-token session context; no tool calling; self-hostable from GitHub; demo worker is third-party relay |
| GrexLabs | llm | GET /models ; POST /chat/completions ; /gen/v1/chat/completions alias ; Anthropic /api/v1/messages ; Gemini /api/v1/gen… | auto:free ; deepseek/deepseek-v4:free ; moonshotai/kimi-k4:free ; zhipu/glm-5.3… | 30 free models listed in /models; FAQ/docs say keyless per-IP 100 req/day, 60/min, 20/10s (fair use), while pricing page says unlimited; prompts processed transiently per FAQ; 304 total models; paid models need sk-gl- k… |
| Vireonix | llm | GET /models ; POST /chat/completions | auto | Found via Russian Habr roundup (2026-09-22) and verified live 2026-12-19; auto routes to MiniMax M3.1 Flash with M3 fallback plus local models; 1,000,000 ctx; 20M input tokens/hour and 200K output tokens/hour per IP; mo… |
| SuperToken (shared public key) | llm | POST /chat/completions ; GET /models (needs key) | st/subq-savant-1.4-free | 250M tokens/day shared across all free-tier users, reset 00:00 UTC; /v1/models returned 401 missing bearer key; page token '710e8a66...' was not accepted as API key - key must be copied from page button in browser; not … |
| ch.at | llm | POST /chat/completions (no /models) ; GET https://ch.at/?q={prompt} ; SSH/DNS TXT | default | OpenAI-compatible chat returned HTTP 500 'API deployment for this resource does not exist' (upstream 429); GET ?q= returned HTML page, ?raw=1 empty; considered degraded/broken today |
| g4f.space (GPT4Free) | llm-rejected | GET /models ; POST /chat/completions (per-upstream paths /api/<provider>) | auto ; srv_<id>:* | Returned 402 insufficient_credits on anonymous test; not directly keyless (PoW wall), logs/upstreams vary |
| OpenCode Zen / Console | llm-rejected | POST /chat/completions | deepseek-v4.1-flash-free ; big-pickle ; mimo-v2.6-flash-free | External request returned 429 FreeUsageLimitError; free tier locked to OpenCode client |
| API AirForce | llm-rejected | GET /models ; POST /chat/completions | codestral-latest ; gpt-oss-20b ; mistral-large-latest (tier=free) | /models public with 673 models and free tier IDs, but chat 401 without key; free plan reported 1 req/min, 1000 req/day |
| VoidAI | llm-rejected | GET /models ; POST /chat/completions | gpt-4o-mini ; gpt-oss-20b ; gpt-5-nano | /models public (99 models, 'free' plan flags), chat needs Authorization |
| NaraRouter | llm-rejected | GET /models ; POST /chat/completions | claude-haiku-5.5 | /models public (51 IDs), free tier reported 7M tokens/day, 10 req/min after Telegram binding |
| ShareLLM | llm-rejected | GET /models | - | Free route after signup: 120 req/5h, 600 req/week |
| Atria | llm-rejected | GET /models | - | Returned 410 Service retired |
| Token Harbor | llm-rejected | GET /models | deepseek-v4-flash:free ; mimo-v2.5:free | Free models at $0 balance but key required |
| Experiential Labs | llm-rejected | GET /models | - | Free models listed on site but keyed |
| WoAiToken | llm-rejected | GET /models | - | New API relay; signup balance |
| FreeRouter | llm-rejected | GET /models | qwen3.8-max | Returned HTTP 530 Cloudflare origin error |
| ModelRouter | llm-rejected | GET /models | - | Returned 404 HTML from nginx |
| APInex | llm-rejected | GET /models | - | Returned 403 HTML (likely Cloudflare challenge) |
| DeepInfra | llm-rejected | GET /models ; POST /chat/completions | - | Catalog public, chat returned 401 missing API key |
| Hack Club AI | llm-rejected | POST /chat/completions | - | Returned 404; directory reports 401 for chat |
| Puter | llm-rejected | POST /drivers/call | - | Returned 401 token_missing; developer needs no key but end user must log into Puter |
| Hugging Face Router | llm-rejected | GET /models | - | Catalog public; inference needs token |
| DuckDuckGo AI Chat | llm-rejected | POST /chat | - | Status now returns x-vqd-hash-1 instead of x-vqd-4; not straightforward keyless |
| Blackbox AI | llm-rejected | POST /chat | - | Returned 404 HTML |
| Qewertyy API | llm-rejected | GET /models | - | Returned 530 |
| Nexra API | llm-rejected | POST /api/chat/gpt | - | DNS did not resolve |
| ElectronHub / Nova-OSS / Nagaa | llm-rejected | - | - | DNS did not resolve on 2026-12-19 |
| Shard AI / Zukijourney | llm-rejected | - | - | Shard AI SSL EOF; Zukijourney Cloudflare challenge 403 |
| Pollinations Image (Classic) | image | GET /prompt/{prompt}?width=&height=&seed=&nologo=true | sana | ~1 image/45s/IP; max 768x768; JPEG; legacy host may deprecate; new gen.pollinations.ai needs key/Pollen |
| GrexLabs Search API | search | GET /api/search?q= (also /api/v1/search) | tavily -> bing-rss -> wikipedia fallback | Free, unlimited and keyless per FAQ; returned 20 results JSON; India-first search |
| OVHcloud Embeddings | embedding | POST /embeddings | bge-m3 ; Qwen3-Embedding-8B ; bge-multilingual-gemma2 | Same 2 RPM/IP/model anonymous limit; returned 200 embedding vector for bge-m3 |
| OVHcloud Riva TTS | tts | POST /text_to_audio | nvr-tts-en-us / de-de / es-es / it-it models | Body schema requires 'language_code' field (422 without it); got 429 rate-limit after prior probes; 16kHz WAV per docs |
| Google Translate TTS (unofficial) | tts | GET /translate_tts?ie=UTF-8&q={text}&tl=en&client=tw-ob | - | Unofficial; short text chunks; may throttle |
| StreamElements TTS | tts | GET /kappa/v2/speech?voice=Brian&text={text} | Brian | Unofficial/public endpoint; may throttle |
| MyMemory Translation | translate | GET /get?q={text}&langpair=en\|es | - | Free quota; attribution required; anonymous daily limit |
| classifier.dev (Jev) | classify | GET /{labels}/{text} ; POST /v1/classify ; POST /v1/systemone (TypeSafe SDK) | jev-1.13.0 | Zero-shot classifier; POST returned spam conf 1.0; GET /spam,not+spam/Win+a+free+iPhone returned 'spam'; MCP https://classifier.dev/mcp |
| HAL-X SystemOne (THX models) | decision | POST /v1/systemone | THX-01 ; THX-02 | noul / choice / score structured decision API; returned calibrated probabilities 200 |
| AI Sense Decide | decision | POST /services/v1/decide | rules engine ; clef / nimble / tev1 decision models | Rule mode + model mode both 200; model mode 60 req/min and 1000 req/UTC day per IP, rule mode 5000 req/day; state must be JSON object; MCP https://aisenseapi.com/mcp |
| FreeSerp REST | search-rest | GET /api.php?q={query} | - | Free web search; also MCP https://freeserp.ai/mcp |
| Sodeom Search REST | search-rest | GET /api/search?q={query} | - | Privacy-first meta search; open source/self-hostable; also MCP https://sodeom.com/mcp |
| Puri.li Search REST | search-rest | GET /api/search?q={query} ; /api/context | - | Also MCP https://puri.li/mcp |
| SCOUTS-AI Search REST | search-rest | GET /api/search?q={query} | - | T4 fallback quality per NodeLoc; also MCP https://scouts-ai.com/mcp |
| Keenable Search REST | search-rest | POST /v1/search/public ; POST /v1/fetch/public (header X-Keenable-Title: <app>) | - | 1000 req/hour per IP, max 10 req/s; logs queries/results without fixed deletion unless enterprise ZDR; MCP https://api.keenable.ai/mcp-public |
| Tavily Keyless REST | search-rest | POST /search ; POST /extract (header X-Tavily-Access-Mode: keyless) | - | First keyless POST /search returned 200; immediate re-test returned HTTP 429 ip_rate_limit_exceeded with Retry-After (shared per-IP cap is strict). Header X-Tavily-Access-Mode: keyless required; omit Authorization. Same… |
| Jina Reader | scrape | GET /http://example.com | - | URL to Markdown; free tier rate-limited |
| DuckDuckGo Instant Answer | search | GET /?q={query}&format=json&no_html=1 | - | Instant answers only, not full web results |
| Open-Meteo | weather | GET /v1/forecast?latitude=52.52&longitude=13.41&current=temperature_2m | - | Non-commercial free tier; no key |
| Wikipedia REST Summary | knowledge | GET /api/rest_v1/page/summary/{title} | - | Public; friendly User-Agent recommended |
| HN Algolia Search | search | GET /api/v1/search?query={q} | - | Hacker News search; public |
| DiceBear Avatars | image | GET /9.x/avataaars/svg?seed={seed} | - | Generated avatar SVG; attribution/license per style |
| QR Server | image | GET /v1/create-qr-code/?size=100x100&data={text} | - | QR code PNG; public |
| Exa MCP | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | web_search_exa, web_fetch_exa, web_search_advanced_exa; no ZDR on anonymous |
| Parallel MCP (legacy) | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | web_search, web_fetch, send_feedback; more reliable anonymous than new endpoint |
| Parallel MCP (new) | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | adds web_decisions, image_search, find_verticals; frequent 429; no trailing slash |
| Keenable MCP | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | search/fetch tools, 1000 req/hour/IP; logs prompts; use /mcp-public to avoid OAuth popup |
| AnySearch MCP | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | search + page fetch; no PDF support; supports max_age_hours: 0 |
| Firecrawl MCP | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | firecrawl_search, firecrawl_scrape, firecrawl_parse; per-IP daily request+credit caps |
| You.com MCP (free) | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | you-search, you-extract, you-discover; ~100 req/day; extract uses cached blend only |
| Tavily MCP (keyless) | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | tavily_search + tavily_extract only; same keyless quota as REST |
| FreeSerp MCP | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | freeserp_search/help/stats/list_endpoints/get; never asks for key |
| Sodeom MCP | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | search, search_news, search_videos; open source |
| Puri.li MCP | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | search + context tools |
| SCOUTS-AI MCP | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | T4 fallback quality; also PyPI scouts-ai-mcp |
| Context7 MCP | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | Library docs lookup |
| DeepWiki MCP | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | Public GitHub repo docs/Q&A; private repos need Devin login |
| GitMCP | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | Docs/repo context for public GitHub repos |
| Hugging Face MCP | mcp-search | Streamable HTTP MCP: POST initialize (verified 200); tools/list not run in this test | - | Public model/dataset/paper search; login unlocks account actions |
| tanod.dev (embed/classify/translate) | other-rejected | POST /v1/embed ; /v1/classify/zero-shot ; /v1/text/translate (X-Tanod-Free: 1) | small-en ; multilingual ; nli-deberta-v3-xsmall | All endpoints returned HTTP 523 (Cloudflare origin unreachable) on 2026-12-19 |
| llmfaucet | other-rejected | - | - | Open project; chat still in development per Oct 2026 catalog; no live endpoint verified |
| bansosAI | other-rejected | - | - | Indonesian LLM service; no keyless API endpoint verified |
