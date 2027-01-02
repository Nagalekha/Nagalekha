<p align="center">
  <img src="assets/banner.svg" alt="Nagalekha Ramesh: software engineer, startup co-founder" width="100%">
</p>

<p align="center">
  <a href="https://nagalekha.lovable.app/"><img src="https://img.shields.io/badge/portfolio-nagalekha.lovable.app-0d1117?style=flat-square&labelColor=f78166" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/nagalekha-ramesh/"><img src="https://img.shields.io/badge/linkedin-nagalekha--ramesh-0d1117?style=flat-square&labelColor=0a66c2" alt="LinkedIn"></a>
  <a href="https://nagalekharamesh.substack.com/"><img src="https://img.shields.io/badge/substack-daily%20posts-0d1117?style=flat-square&labelColor=ff6719" alt="Substack"></a>
  <a href="mailto:nagalekha2009@gmail.com"><img src="https://img.shields.io/badge/email-say%20hi-0d1117?style=flat-square&labelColor=d2a8ff" alt="Email"></a>
</p>

<br>

Hi, I'm Nagalekha. I've spent the last several years writing software that people actually lean on: messaging platforms in Bangalore, a ticketing startup I co-founded on the side, and now reliability tooling for the on-call engineers at **SS&C Technologies**.

What I like best is the stretch between "this is annoying" and "this is fixed." Ticketdude started because event check-in took organizers five hours. It now takes thirty minutes, and that had less to do with clever code than with standing at the registration desk and watching where people got stuck.

I finished my **MS in Software Engineering at Northeastern** in December 2025 (3.92 GPA). Along the way I TA'd Web Design & UX for 200+ students and helped them ship their first full-stack apps.

<br>

### Right now

- Site Reliability Engineer at **SS&C Technologies** (Waltham, MA), building internal AI tools for incident response
- Running engineering at **Ticketdude**, which is live and in production
- Contributing to open source: <!-- OSS-SUMMARY:START -->**5 PRs merged** into [hoverzoom](https://github.com/extesy/hoverzoom), 27 more in review<!-- OSS-SUMMARY:END -->
- Writing a post a day on [Substack](https://nagalekharamesh.substack.com/), learning in public across AI, React, JavaScript, Python and Node.js

<br>

### Open source

I pick up real issues in projects people use every day, reproduce them, and send small, well-tested fixes.

<!-- OSS-TABLE:START -->

| Project | What I changed | Status |
|:--|:--|:--|
| [**std**](https://github.com/denoland/std)<br><sub>TypeScript · 3.6k★</sub> | [Don't write a decimal point for %f and %e with a precision of 0](https://github.com/denoland/std/pull/7424). With a precision of 0, `%f` and `%e` wrote a decimal point with no digits after it. | ![](https://img.shields.io/github/pulls/detail/state/denoland/std/7424?style=flat-square&label=%237424) |
|  | [Treat `]` right after `[` or `[!` as a literal in globToRegExp()](https://github.com/denoland/std/pull/7423). In POSIX and bash globs, a `]` that comes right after `[` or `[!` is a literal character and does not close the bracket expression. | ![](https://img.shields.io/github/pulls/detail/state/denoland/std/7423?style=flat-square&label=%237423) |
|  | [Ignore the stack trace when comparing errors in equal()](https://github.com/denoland/std/pull/7422). `equal()` (and so `assertEquals()`) compares every own and inherited property of non-plain objects, which for errors includes `stack`. | ![](https://img.shields.io/github/pulls/detail/state/denoland/std/7422?style=flat-square&label=%237422) |
|  | [Accept v8 and Max UUIDs in validate()](https://github.com/denoland/std/pull/7421). `validate()` rejected two kinds of UUID defined by RFC 9562. | ![](https://img.shields.io/github/pulls/detail/state/denoland/std/7421?style=flat-square&label=%237421) |
|  | [Parse Partitioned, SameSite case and whitespace in getSetCookies()](https://github.com/denoland/std/pull/7420) | ![](https://img.shields.io/github/pulls/detail/state/denoland/std/7420?style=flat-square&label=%237420) |
|  | [Reject duplicate keys](https://github.com/denoland/std/pull/7419). `parse()` accepts TOML that defines the same key twice and keeps the last value. | ![](https://img.shields.io/github/pulls/detail/state/denoland/std/7419?style=flat-square&label=%237419) |
|  | [Expand undefined variables to an empty string](https://github.com/denoland/std/pull/7418). When an unquoted value references a variable that is not defined, has no default, and is not in the environment, `parse()` inserts the text `undefined`. | ![](https://img.shields.io/github/pulls/detail/state/denoland/std/7418?style=flat-square&label=%237418) |
|  | [Accept decimal numbers with an explicit !!int tag](https://github.com/denoland/std/pull/7415). `parse()` throws for any decimal number tagged `!!int`, even though the same value without the tag parses fine. | ![](https://img.shields.io/github/pulls/detail/state/denoland/std/7415?style=flat-square&label=%237415) |
|  | [Keep the root in windows.dirname() for forward-slash paths](https://github.com/denoland/std/pull/7414). `windows.dirname()` strips the trailing `/` of a root when the path uses forward slashes. | ![](https://img.shields.io/github/pulls/detail/state/denoland/std/7414?style=flat-square&label=%237414) |
| [**okta-sdk-nodejs**](https://github.com/okta/okta-sdk-nodejs)<br><sub>JavaScript · 106★</sub> | [Add a current TypeScript System Log example to the README](https://github.com/okta/okta-sdk-nodejs/pull/553). Fixed the `};)` syntax error in the 4.5.x TypeScript example. | ![](https://img.shields.io/github/pulls/detail/state/okta/okta-sdk-nodejs/553?style=flat-square&label=%23553) |
| [**BrowserGym**](https://github.com/ServiceNow/BrowserGym)<br><sub>Python · 1.5k★</sub> | [Fix WebArenaLite URLEvaluator host/path matching and \|OR\| branches](https://github.com/ServiceNow/BrowserGym/pull/461). Anchored matching: host is compared exactly and the path must equal the reference path or be a sub-path of it (segment boundary), instead of a substring check on `netloc… | ![](https://img.shields.io/github/pulls/detail/state/ServiceNow/BrowserGym/461?style=flat-square&label=%23461) |
| [**okta-sdk-golang**](https://github.com/okta/okta-sdk-golang)<br><sub>Go · 215★</sub> | [Use earliest X-Rate-Limit-Reset and floor 429 backoff at 1s](https://github.com/okta/okta-sdk-golang/pull/625). `Get429BackoffTime` had two bugs: It read only the first `X-Rate-Limit-Reset` header (`resp.Header.Get`), so when Okta sends several (one per rate-limit bucket), an… | ![](https://img.shields.io/github/pulls/detail/state/okta/okta-sdk-golang/625?style=flat-square&label=%23625) |
| [**deno**](https://github.com/denoland/deno)<br><sub>Rust · 109k★</sub> | [Match Node's error message for invalid process.exitCode](https://github.com/denoland/deno/pull/37488). Setting `process.exitCode` or calling `process.exit()` with a value that is not a number throws `ERR_INVALID_ARG_TYPE`, which is right, but the message says `must be… | ![](https://img.shields.io/github/pulls/detail/state/denoland/deno/37488?style=flat-square&label=%2337488) |
|  | [Escape lone surrogates when inspecting strings](https://github.com/denoland/deno/pull/37487). `Deno.inspect` and `node:util.inspect` replace unpaired UTF-16 surrogates in strings with U+FFFD. | ![](https://img.shields.io/github/pulls/detail/state/denoland/deno/37487?style=flat-square&label=%2337487) |
|  | [Don't print an own Symbol.toStringTag twice in inspect](https://github.com/denoland/deno/pull/37486). If an object has `Symbol.toStringTag` as its own enumerable property, `Deno.inspect` and `node:util.inspect` print the tag twice: once as the `Object [Tag]` prefix and… | ![](https://img.shields.io/github/pulls/detail/state/denoland/deno/37486?style=flat-square&label=%2337486) |
|  | [Set Node error codes for invalid cipher key and IV](https://github.com/denoland/deno/pull/37485). `crypto.createCipheriv` throws for an invalid key length, IV or auth tag length, but the error has no `code`. | ![](https://img.shields.io/github/pulls/detail/state/denoland/deno/37485?style=flat-square&label=%2337485) |
|  | [Implement util.types.isExternal](https://github.com/denoland/deno/pull/37484). `util.types.isExternal` was missing from `node:util`, so calling it threw `TypeError: util.types.isExternal is not a function`. | ![](https://img.shields.io/github/pulls/detail/state/denoland/deno/37484?style=flat-square&label=%2337484) |
|  | [Support numericSeparator in util.inspect](https://github.com/denoland/deno/pull/37483). `util.inspect()` and `util.formatWithOptions()` from `node:util` ignored the `numericSeparator` option. | ![](https://img.shields.io/github/pulls/detail/state/denoland/deno/37483?style=flat-square&label=%2337483) |
|  | [Wrap symbol keys in brackets in util.inspect](https://github.com/denoland/deno/pull/37482). `util.inspect()` from `node:util` printed symbol keys without brackets. | ![](https://img.shields.io/github/pulls/detail/state/denoland/deno/37482?style=flat-square&label=%2337482) |
|  | [Throw ERR_INVALID_BUFFER_SIZE from Buffer swap methods](https://github.com/denoland/deno/pull/37480). `buf.swap16()`, `swap32()` and `swap64()` threw a plain `RangeError` when the buffer length is not a multiple of the word size, so `err.code` was `undefined`. | ![](https://img.shields.io/github/pulls/detail/state/denoland/deno/37480?style=flat-square&label=%2337480) |
|  | [Apply maxArrayLength to Set and Map in util.inspect](https://github.com/denoland/deno/pull/37478). `util.inspect()` from `node:util` ignored `maxArrayLength` for `Set` and `Map`, so every entry was printed. | ![](https://img.shields.io/github/pulls/detail/state/denoland/deno/37478?style=flat-square&label=%2337478) |
|  | [Don't leak internal fields from url.urlToHttpOptions](https://github.com/denoland/deno/pull/37477). `url.urlToHttpOptions()` behaved differently from Node.js in two ways. | ![](https://img.shields.io/github/pulls/detail/state/denoland/deno/37477?style=flat-square&label=%2337477) |
|  | [Keep ";" and "=" in quoted multipart names and filenames](https://github.com/denoland/deno/pull/37465). `parseContentDisposition` split the `Content-Disposition` header on every `;` and then every `=`, including the ones inside quoted values. | ![](https://img.shields.io/github/pulls/detail/state/denoland/deno/37465?style=flat-square&label=%2337465) |
| [**core**](https://github.com/home-assistant/core)<br><sub>Python · 94k★</sub> | [Spread Mill statistics requests over minutes 3–11 of the hour](https://github.com/home-assistant/core/pull/200264). All Mill installations fetched statistics at the same minute every hour, which caused bursts of requests to the Mill API and led to 503 errors and 429 rate-limit… | ![](https://img.shields.io/github/pulls/detail/state/home-assistant/core/200264?style=flat-square&label=%23200264) |
| [**qiskit**](https://github.com/Qiskit/qiskit)<br><sub>Python · 8.1k★</sub> | [Clamp only rounding errors in XXDecomposer's safe_arccos](https://github.com/Qiskit/qiskit/pull/17958). safe_arccos clamped arguments up to 0.005 outside [-1, 1] to 0 or pi. xx_circuit_step relies on a NaN to reject Weyl reflections and shifts without a solution, so such a… | ![](https://img.shields.io/github/pulls/detail/state/Qiskit/qiskit/17958?style=flat-square&label=%2317958) |
|  | [Respect loose constraints in transpile when dt is given](https://github.com/Qiskit/qiskit/pull/17939). When `transpile` or `generate_preset_pass_manager` gets a `backend` and `dt`, it took the path that copies the backend target and only changes `dt`. | ![](https://img.shields.io/github/pulls/detail/state/Qiskit/qiskit/17939?style=flat-square&label=%2317939) |
| [**hoverzoom**](https://github.com/extesy/hoverzoom)<br><sub>Chrome extension · 2.1k★</sub> | [Added LiveChart.me support](https://github.com/extesy/hoverzoom/pull/1879) for full-size anime posters and streaming logos, by swapping each image's small variant for the large one. | ![](https://img.shields.io/github/pulls/detail/state/extesy/hoverzoom/1879?style=flat-square&label=%231879) |
|  | [Added Bid416 support](https://github.com/extesy/hoverzoom/pull/1878) for full-size auction lot photos. | ![](https://img.shields.io/github/pulls/detail/state/extesy/hoverzoom/1878?style=flat-square&label=%231878) |
|  | [Added Weidian support](https://github.com/extesy/hoverzoom/pull/1876) by stripping the CDN resize parameters to get the original upload. | ![](https://img.shields.io/github/pulls/detail/state/extesy/hoverzoom/1876?style=flat-square&label=%231876) |
|  | [Spotify covers stopped zooming](https://github.com/extesy/hoverzoom/pull/1874) after Spotify removed the page token the plugin relied on. Rewrote it to get full-size art without the API. | ![](https://img.shields.io/github/pulls/detail/state/extesy/hoverzoom/1874?style=flat-square&label=%231874) |
|  | [Added ShopGoodwill support](https://github.com/extesy/hoverzoom/pull/1873) by mapping its thumbnail URLs to the original images. Closes a long-standing user request. | ![](https://img.shields.io/github/pulls/detail/state/extesy/hoverzoom/1873?style=flat-square&label=%231873) |
| [**NiceGUI**](https://github.com/zauberzeug/nicegui)<br><sub>Python UI framework · 16k★</sub> | [Fixed text inputs showing stale values](https://github.com/zauberzeug/nicegui/pull/6694) when a change handler rewrites what the user typed. Covers six input types, with tests. | ![](https://img.shields.io/github/pulls/detail/state/zauberzeug/nicegui/6694?style=flat-square&label=%236694) |

<!-- OSS-TABLE:END -->

<sub>Updated automatically every hour · [All my open source PRs →](https://github.com/search?q=is%3Apr+author%3ANagalekha+author%3ANagalekhaRamesh+-user%3ANagalekha+-user%3ANagalekhaRamesh+-org%3Anagalekha-ramesh-csye6225+-user%3AKetanKeshava+-org%3Aaed5100&type=pullrequests&s=created&o=desc)</sub>

<br>

### Writing

<table>
<tr>
<td>

I'm writing a **beginner-to-pro series on [Substack](https://nagalekharamesh.substack.com/)**, one post a day, across five tracks: **AI, React, JavaScript, Python and Node.js**. Each post starts from a real bug or question, runs real code, and ends with something you can build. Each track ends in a portfolio project, from an AI study-planner agent to a FastAPI campus marketplace.

**Latest posts**
<!-- SUBSTACK-POSTS:START -->
- [React Components and Props, Explained by One Brown Button](https://nagalekharamesh.substack.com/p/components-and-props-thinking-in)
- [How Machines Actually Learn, and Why My Loss Hit Infinity](https://nagalekharamesh.substack.com/p/how-machines-learn-the-training-loop)
- [What Node.js Actually Is (and How One CSV Export Froze My Server)](https://nagalekharamesh.substack.com/p/nodejs-is-not-a-language-and-that)
- [What Python Does When You Hit Run (and Why __pycache__ Exists)](https://nagalekharamesh.substack.com/p/what-happens-when-you-hit-run-on)
- [The Loop That Printed 3 Three Times, and How JavaScript Really Runs](https://nagalekharamesh.substack.com/p/what-actually-happens-when-javascript)
<!-- SUBSTACK-POSTS:END -->

<a href="https://nagalekharamesh.substack.com/"><img src="https://img.shields.io/badge/Read%20%26%20subscribe-nagalekharamesh.substack.com-ff6719?style=for-the-badge&logo=substack&logoColor=white" alt="Read on Substack"></a>

</td>
</tr>
</table>

<br>

### Building in public

Each Substack track ends in a real project that I build post by post, from an empty folder to deployed. The code goes up here as each series reaches it.

| Project | Track | What it is | Lands |
|:--|:--|:--|:--|
| **Cohort** | AI · *Zero to Agent* | A study-planner agent for students that reads deadlines and calendars, remembers what you've submitted, streams its answers and stays under a cost budget. Built evals-first. <br><sub>Python · tool calling · memory · eval harness</sub> | Apr–May 2027 |
| **Pickup** | React · *React, Slowly* | An app for finding and joining pickup games nearby, with auth, big validated forms and preview deploys for every branch. <br><sub>React · TypeScript · TanStack Query · react-hook-form · Zod</sub> | Apr–May 2027 |
| **Swapshelf** | Python · *Python, Properly* | A campus marketplace API for swapping textbooks and gear, with JWT auth, live chat over websockets, tests, and an LLM step with proper retries. <br><sub>FastAPI · SQLModel · WebSockets · pytest</sub> | Apr–May 2027 |
| **A tiny reactive library** | JS · *Under the Hood JS* | Signals, effects and DOM rendering written from scratch, followed by my own test runner and bundler to go with them. <br><sub>Vanilla JavaScript · no dependencies</sub> | Apr–Jul 2027 |
| **A production Node backend** | Node · *Server Side Notes* | The unglamorous work that keeps a backend alive: job queues, distributed tracing, load tests and hunting down a memory leak. <br><sub>Node · BullMQ · OpenTelemetry · heap snapshots</sub> | Apr–Jul 2027 |

<sub>Follow along on [Substack](https://nagalekharamesh.substack.com/) to see each one come together.</sub>

<br>

### A few things I've built

<table>
<tr>
<td width="50%" valign="top">

**[Ticketdude](https://nagalekha.lovable.app/#projects)** · co-founder & tech lead<br>
<sub>Django · React · Flutter · Celery · Redis · MySQL · LLaMA</sub>

End-to-end ticketing for event organizers: sales, on-site check-in, post-event reporting. Six-figure ARR, **100K+ tickets** sold, used at Duke and Northeastern. Check-in for a 2,000-person event went from 5 hours to 30 minutes.

</td>
<td width="50%" valign="top">

**Incident analysis assistant** · SS&C<br>
<sub>LangChain · Amazon Bedrock (Claude) · Chroma · Flask</sub>

RAG over **10K+ ServiceNow incidents** so engineers in a live war room can ask "have we seen this before?" and get an answer grounded in real tickets. Used by 15+ engineers and cut **MTTR by 30%**.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**COE Advising Bot** · Northeastern<br>
<sub>Flask · OpenAI API · JavaScript</sub>

A 24/7 advising assistant for the College of Engineering's **6K+ grad students**. It answers the questions advisors kept getting over and over, so they can spend their time on the hard ones.

</td>
<td width="50%" valign="top">

**SRE automation suite** · SS&C<br>
<sub>Flask · async workers · ServiceNow API · Splunk</sub>

Self-serve Akamai cache purges with auto-filed change requests (**95% less manual work**), plus a cached metrics layer that brought capacity queries from ~60s down to **~1ms**.

</td>
</tr>
<tr>
<td width="50%" valign="top">

**[EnergX](https://github.com/Nagalekha/EnergX)** · 🏆 Best Technical Innovation, SHEHack'25<br>
<sub>TypeScript · Hugging Face · Web Speech API</sub>

Mood and energy journaling you can do by voice. Sentiment analysis turns a 30-second ramble into trends you can actually see.

</td>
<td width="50%" valign="top">

**AnimaGo** · 🏆 Best Design, CivicHack'25<br>
<sub>FastAPI · PyTorch · YOLOv8 · SAM2 · OpenCV</sub>

An AR game for wildlife conservation. Point your camera at an animal, get real-time species recognition, and add the sighting to a global biodiversity heatmap.

</td>
</tr>
</table>

<br>

### How I got here

```text
2020  DotGo               Associate Software Engineer      Bangalore
2021  Gupshup             Software Engineer, Conv. AI      Bangalore
2023  Northeastern        MS Software Engineering (3.92)   Boston
2024  Northeastern GSE    Advising Assistant + TA          Boston
2025  SS&C Technologies   Site Reliability Engineer        Waltham
 ──   Ticketdude          Co-founder, the whole way through
```

<br>

### What I reach for

<p>
  <img src="https://skillicons.dev/icons?i=python,ts,js,java,react,nextjs,nodejs,flask,django,flutter&perline=10" alt="Languages and frameworks"><br>
  <img src="https://skillicons.dev/icons?i=aws,docker,kubernetes,terraform,kafka,githubactions,postgres,mysql,mongodb,redis&perline=10" alt="Cloud, infra and data">
</p>

Plus LangChain, Bedrock, Hugging Face, PyTorch for the AI side, and Splunk, Dynatrace and ServiceNow for the on-call side.

<br>

### Elsewhere

Back in undergrad, I co-authored a paper at **IEEE CONECCT 2021** on predicting mortality in cardiovascular patients with ensemble learning. These days I write daily on [Substack](https://nagalekharamesh.substack.com/), now and then on [Medium](https://medium.com/@nagalekha2009), and I'm always up for a hackathon.

If you're building something interesting in AI tooling, reliability, or anything 0 → 1, I'd like to hear about it. The fastest way to reach me is [LinkedIn](https://www.linkedin.com/in/nagalekha-ramesh/).

<br>

<p align="center"><sub>Boston, MA</sub></p>
