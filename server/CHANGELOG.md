# Changelog

## [0.42.0](https://git.apj.dev/lordmuffin/jarvis-voice/compare/server-v0.41.0...server-v0.42.0) (2026-11-29)


### Features

* **server:** pull our images from git.apj.dev with a registry Secret ([2514b3c](https://git.apj.dev/lordmuffin/jarvis-voice/commit/2514b3c149363880d7c005fddb33676040fd3738))
* **server:** Flux tenant entries for live and lab, with the absorbed objects ([4216006](https://git.apj.dev/lordmuffin/jarvis-voice/commit/4216006a16a53380d5bffb1f49e019e597a3e0b9))
* **server:** ready the channel overlays for the Flux tenant stubs ([91c96b8](https://git.apj.dev/lordmuffin/jarvis-voice/commit/91c96b87a947c2013a3381d1c6fac32115283d74))
* **server:** publish notes to Forgejo as well as GitHub ([c756787](https://git.apj.dev/lordmuffin/jarvis-voice/commit/c756787d3dbaa4a8634c28f916039606434567e6))


### Documentation

* **server:** Flux tenant layout and the platform handoff for the swap ([a134a43](https://git.apj.dev/lordmuffin/jarvis-voice/commit/a134a433491887751927b169fca9d40625463269))

## [0.41.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.40.0...server-v0.41.0) (2026-11-05)


### Features

* **server:** answer held asks from the Notes vault ([8f917a4](https://github.com/lordmuffin/jarvis-voice/commit/8f917a4f99767efb08835ab12def2510bc04174b))
* **server:** held asks read passages from the owner's Notes vault ([29d9d73](https://github.com/lordmuffin/jarvis-voice/commit/29d9d734acba3d4535f513c1ad6052e2c5d0ee21))
* **server:** vault passages for the held ask ([1e76dd4](https://github.com/lordmuffin/jarvis-voice/commit/1e76dd4d3336639d84e634705f9f2e5e70dff04d))


### Bug Fixes

* **server:** EchoGuard catches a reply heard back from a phone speaker ([1574197](https://github.com/lordmuffin/jarvis-voice/commit/1574197ed4342b3cd28914c8cf34423f98365435))
* **server:** EchoGuard catches a reply heard back from a phone speaker ([01e1cfa](https://github.com/lordmuffin/jarvis-voice/commit/01e1cfa289f0d37856c6394167be17cc021860f1))


### Documentation

* **server:** held asks answered from the Notes vault ([c20eccb](https://github.com/lordmuffin/jarvis-voice/commit/c20eccb2794d52dbeeaa7eb89eaf36550a877145))

## [0.40.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.39.0...server-v0.40.0) (2026-11-05)


### Features

* **linux:** hold to ask, spoken through headphones ([2aca2cf](https://github.com/lordmuffin/jarvis-voice/commit/2aca2cf35f4eef6d616fa99f2bf440bc1c1e3782))
* **server:** the capture daemon's status says whether it records system audio ([58cbe25](https://github.com/lordmuffin/jarvis-voice/commit/58cbe25e05707e07c7aa147e74993d33345e903b))
* **server:** the headless client can hold to ask ([bfc30a8](https://github.com/lordmuffin/jarvis-voice/commit/bfc30a875b8a9d451a8d395161c53f1004eb3a10))

## [0.39.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.38.0...server-v0.39.0) (2026-11-05)


### Features

* **server:** the ask names the next seven days ([9d3566b](https://github.com/lordmuffin/jarvis-voice/commit/9d3566b447f9023e4b167bc00d38550de1b645c2))
* **server:** the ask names the next seven days ([f880562](https://github.com/lordmuffin/jarvis-voice/commit/f88056201dd14fa11cdbc1fc8290a615c47f6c20))
* **server:** voice on in base, on interactive, for live and lab ([4c46165](https://github.com/lordmuffin/jarvis-voice/commit/4c46165b45daab0cd90c19ff2019c955f9d4c33d))
* **server:** voice on live ([7b31e48](https://github.com/lordmuffin/jarvis-voice/commit/7b31e48ba676ac6ea99a32230f466597c83ef15c))

## [0.38.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.37.1...server-v0.38.0) (2026-11-05)


### Features

* **server:** name the next seven days in the voice request ([828c454](https://github.com/lordmuffin/jarvis-voice/commit/828c4542abf4a42ee7ed421842d11e5d7c416009))
* **server:** name the next seven days in the voice request ([5763ed5](https://github.com/lordmuffin/jarvis-voice/commit/5763ed5e882a3c84aee3981f6160784c9d29cce1))
* **server:** shorter voice replies ([50fdc80](https://github.com/lordmuffin/jarvis-voice/commit/50fdc80e8e69e0ee3ae8be4ac7942fe828c546cf))
* **server:** voice on lab, timezone and day table ([428633e](https://github.com/lordmuffin/jarvis-voice/commit/428633e1810562c1a395974f5344719b4f99bfa2))


### Bug Fixes

* **server:** owner's timezone everywhere, and set it in base ([305a249](https://github.com/lordmuffin/jarvis-voice/commit/305a249421a64622a8c7c33cd3cabfa35cb62928))
* **server:** poll MediaMTX only once the auth hook listens ([f93e80d](https://github.com/lordmuffin/jarvis-voice/commit/f93e80d5d64a2cf85fee8f0f5e49ee7f39090183))
* **server:** reach the MediaMTX auth hook before the pod is Ready ([02b7bf8](https://github.com/lordmuffin/jarvis-voice/commit/02b7bf82c391202962dfd3d43190c34fd5f9c4a2))
* **server:** stop the MediaMTX 401s at every startup ([73b80cf](https://github.com/lordmuffin/jarvis-voice/commit/73b80cffc08d27c5a101bf2ff28b71f4ef66e98c))


### Documentation

* **plans:** ask eval on gemma4-e4b ([381f137](https://github.com/lordmuffin/jarvis-voice/commit/381f137476a24335a5321643c82ae44110d7fe71))

## [0.37.1](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.37.0...server-v0.37.1) (2026-11-05)


### Bug Fixes

* **server:** name the owner's date in the voice request and the ask ([c425632](https://github.com/lordmuffin/jarvis-voice/commit/c425632ebc0c8385dd1845eefcafe129d472c776))
* **server:** name the owner's date in the voice request and the ask ([5172505](https://github.com/lordmuffin/jarvis-voice/commit/51725053fbe126fdb6cac6aab12c83f65a4c1e49))

## [0.37.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.36.1...server-v0.37.0) (2026-11-04)


### Features

* **server:** fix the voice request R2 found faulty, and dedupe voice repeats ([94ba3d1](https://github.com/lordmuffin/jarvis-voice/commit/94ba3d185cda019b254c3af5c7126ee48f9bfa54))
* **server:** voice request R2 found faulty, and a voice dedupe ([f9932e8](https://github.com/lordmuffin/jarvis-voice/commit/f9932e8a787b82b1e2328cec19b9ba6f2ca30ef4))

## [0.36.1](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.36.0...server-v0.36.1) (2026-11-04)


### Bug Fixes

* **deploy:** send each channel's own litellm-proxy key ([25b766e](https://github.com/lordmuffin/jarvis-voice/commit/25b766eee2f87ca54bc3dfcf1e37ea1cbb8024c8))
* **deploy:** send each channel's own litellm-proxy key ([fc1db93](https://github.com/lordmuffin/jarvis-voice/commit/fc1db93fe797e5a3c847a475b2d15bacea5d6203))
* **server:** stream-key rotate, and revoked stream names can be reused ([052decd](https://github.com/lordmuffin/jarvis-voice/commit/052decd7d3fbd7796ce16f046bc142ca660326f6))
* **server:** stream-key rotate, and revoked stream names can be reused ([ec9484d](https://github.com/lordmuffin/jarvis-voice/commit/ec9484d5433ad89b076559736820e18c95fcdba9))
* **server:** wait 180 s before a pushed stream counts as stopped ([636dc92](https://github.com/lordmuffin/jarvis-voice/commit/636dc926e2b9f456d054e10be17950bdb5896fa5))
* **server:** wait 180 s before a pushed stream counts as stopped ([90b6fa5](https://github.com/lordmuffin/jarvis-voice/commit/90b6fa56cad3a801880e3f7af275015020d9a89b))

## [0.36.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.35.0...server-v0.36.0) (2026-11-03)


### Features

* **server:** a producer connection can take its tickets from a ticket source ([929824f](https://github.com/lordmuffin/jarvis-voice/commit/929824fe21367ef8e25ea40fa89675bcf54e5125))
* **server:** decode one audio track of a pushed stream to the wire codec ([7d3d47c](https://github.com/lordmuffin/jarvis-voice/commit/7d3d47cc1ae532dca19fbc0e11743f4de9fb2954))
* **server:** ingest keys, the publish-only credential for pushed streams ([cfc4ef6](https://github.com/lordmuffin/jarvis-voice/commit/cfc4ef665a4b2e1f61701fc6dcd57f78373e1800))
* **server:** live sessions from OBS and phones over RTMP/SRT (MediaMTX, lab only) ([60e8bdc](https://github.com/lordmuffin/jarvis-voice/commit/60e8bdc3e605f227c0d74b3de26c674602571ba0))
* **server:** MediaMTX API client: online paths and their audio tracks ([ed9748b](https://github.com/lordmuffin/jarvis-voice/commit/ed9748b030e79e0699d9cd7afcd65371ced210a1))
* **server:** MediaMTX auth hook: publish with the path's key, read only as the server ([fde2934](https://github.com/lordmuffin/jarvis-voice/commit/fde2934aa95a824e0974453830b839c085e41d74))
* **server:** MediaMTX stream ingest manifests, on in lab, fenced and off in live ([951912b](https://github.com/lordmuffin/jarvis-voice/commit/951912b68aafe7d4452ac505ee2cedd37fb1d784))
* **server:** run stream ingest and its auth hook when enabled, and a stream-key CLI ([2dad9d1](https://github.com/lordmuffin/jarvis-voice/commit/2dad9d10da11d9d553710c50b2ddeb42ef7aad4f))
* **server:** stream ingest: pushed streams become live sessions that survive drops ([906bf42](https://github.com/lordmuffin/jarvis-voice/commit/906bf426d70193ce51dee9f00adfc0324a8fec4c))


### Documentation

* stream from OBS or a phone into Jarvis Live ([e94aaaf](https://github.com/lordmuffin/jarvis-voice/commit/e94aaaf66983949cf2115ce45239091d275e3f72))

## [0.35.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.34.2...server-v0.35.0) (2026-11-03)


### Features

* **linux:** land the dictation trigger, text and eval pull on main ([872386b](https://github.com/lordmuffin/jarvis-voice/commit/872386bb830b58da8e5b54c98ca771ca94750110))
* **linux:** pull an STT eval set from the server ([c9872d3](https://github.com/lordmuffin/jarvis-voice/commit/c9872d31cf243089ce563953ddc2306d3d395203))

## [0.34.2](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.34.1...server-v0.34.2) (2026-11-03)


### Bug Fixes

* **server:** record a held ask's playback in the order the client sent it ([58d3001](https://github.com/lordmuffin/jarvis-voice/commit/58d300169e685ff94649cda5a4cbfc8394934ff8))
* **server:** record a held ask's playback in the order the client sent it ([f516ea4](https://github.com/lordmuffin/jarvis-voice/commit/f516ea4dc11ef795541976bb798fdecb4ead4830))

## [0.34.1](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.34.0...server-v0.34.1) (2026-11-03)


### Bug Fixes

* **server:** run the nightly backup on the app's node ([1fc747a](https://github.com/lordmuffin/jarvis-voice/commit/1fc747ab6c88d17ac15fbcfa94202ebc9ab7707f))
* **server:** run the nightly backup on the app's node ([7ff12f9](https://github.com/lordmuffin/jarvis-voice/commit/7ff12f95cc55c76f05f8585633dbafe1e9e76acf))

## [0.34.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.33.1...server-v0.34.0) (2026-11-03)


### Features

* **server:** add hold-to-ask messages to protocol v1 ([3ec807b](https://github.com/lordmuffin/jarvis-voice/commit/3ec807bf5c2aebbb7e88c978ceb25370c5075ce3))
* **server:** answer a held ask from the session, or file it ([3ed6560](https://github.com/lordmuffin/jarvis-voice/commit/3ed656095d282126464e7de0f4975afd46e6fdb9))
* **server:** hold to ask, answered on the device (R6, 1 of 3) ([c77012b](https://github.com/lordmuffin/jarvis-voice/commit/c77012bf3c48d57e3ffb6c39a04c09bd59320d8c))

## [0.33.1](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.33.0...server-v0.33.1) (2026-11-03)


### Bug Fixes

* **android,macos:** show transcription offline and queued sessions ([49924e3](https://github.com/lordmuffin/jarvis-voice/commit/49924e367c0280c506190127659bd11ac894163f))
* **server:** keep audio while Whisper is away and transcribe it later ([94e244f](https://github.com/lordmuffin/jarvis-voice/commit/94e244f14bbe7bac28fe8964168200a17e723369))
* **server:** keep audio while Whisper is away and transcribe it when a tier returns ([f8264d1](https://github.com/lordmuffin/jarvis-voice/commit/f8264d1512af2ee3266098331054f06f48d8a632))
* **server:** probe whisper-cpp's health at its root, try dead tiers once per probe ([dd57393](https://github.com/lordmuffin/jarvis-voice/commit/dd57393e7d1a834cf21a6bde99678181fb5755eb))

## [0.33.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.32.2...server-v0.33.0) (2026-11-02)


### Features

* **server:** name Flash as the copilot's model ([e42e011](https://github.com/lordmuffin/jarvis-voice/commit/e42e01176682918a1bc5b8fb17f351d36e5abadc))
* **server:** name Flash as the copilot's model and set its SLO to 15 s ([1a9718e](https://github.com/lordmuffin/jarvis-voice/commit/1a9718e40bd4b6755f3c2d62828e2c75811aa3ac))
* **server:** raise the copilot round-trip SLO from 8 s to 15 s ([85f33d8](https://github.com/lordmuffin/jarvis-voice/commit/85f33d8bfca08e8dbed355d2260629091c30743a))

## [0.32.2](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.32.1...server-v0.32.2) (2026-11-02)


### Bug Fixes

* **server:** require every CopilotDelta key in the schema sent to the model ([4be3bcb](https://github.com/lordmuffin/jarvis-voice/commit/4be3bcbc2059dc808de064c327d2f75c79f13cb2))
* **server:** require every CopilotDelta key so Flash returns actions ([14abcdc](https://github.com/lordmuffin/jarvis-voice/commit/14abcdc7d8a9a63ffeac98b9eaeb0256cc6a552b))

## [0.32.1](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.32.0...server-v0.32.1) (2026-11-02)


### Bug Fixes

* **probe:** gate the copilot report on gateway rows only ([2377988](https://github.com/lordmuffin/jarvis-voice/commit/23779887dc69a67635000ab5eba8618ddb878b13))
* **probe:** keep the slot guard alive and fail closed on any bad read ([b50fcf5](https://github.com/lordmuffin/jarvis-voice/commit/b50fcf569b3928f91980b84dc75012f558495702))
* **probe:** stop counting the probe's own request as a busy slot ([ce30c0e](https://github.com/lordmuffin/jarvis-voice/commit/ce30c0efe05fa0549faaf71c962014689b9c03fd))
* **probe:** stop on memory, restarts and bad reads, and recheck the 3B verdict ([eff6de5](https://github.com/lordmuffin/jarvis-voice/commit/eff6de5d066dad5d7ac15029d545af623ed5e458))
* **probe:** stop on the small model's memory and on a restart ([8cb9003](https://github.com/lordmuffin/jarvis-voice/commit/8cb90032ffd1010a319c645c0ee2129319105bfd))

## [0.32.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.31.1...server-v0.32.0) (2026-11-02)


### Features

* **probe:** replay the copilot's request on Flash and on a small model ([376eea3](https://github.com/lordmuffin/jarvis-voice/commit/376eea3229aa67ad9d402e3b0f2454fa5281afc1))

## [0.31.1](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.31.0...server-v0.31.1) (2026-11-01)


### Bug Fixes

* **server:** turn reasoning off for the live LLM callers ([6d10600](https://github.com/lordmuffin/jarvis-voice/commit/6d10600d58407a4db8bb9ed1a7774848822ee0dc))
* **server:** turn reasoning off for the live LLM callers ([c96584c](https://github.com/lordmuffin/jarvis-voice/commit/c96584cabec9a01e05a9ed5b81bfa23e87b4c460))

## [0.31.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.30.0...server-v0.31.0) (2026-11-01)


### Features

* **probe:** add the voice request body ([b840eac](https://github.com/lordmuffin/jarvis-voice/commit/b840eace630e8aff0bba25da2992377b76908511))
* **probe:** call the voice route as the client does ([16eb6db](https://github.com/lordmuffin/jarvis-voice/commit/16eb6db0eecf60ebf51f06ddbc2e2ace28b53b3a))
* **probe:** run arm V in pairs and report it against the gate ([13a8fbc](https://github.com/lordmuffin/jarvis-voice/commit/13a8fbc39b9da3bad5611f5f3a96be7df195a8c0))
* **scripts:** add the voice-shaped arm to the LLM probe ([6b0dfcf](https://github.com/lordmuffin/jarvis-voice/commit/6b0dfcf134d5b51ab465f707d53c59be8f1db055))


### Bug Fixes

* **server:** don't report the LLM down while a session starts ([5fe5b2e](https://github.com/lordmuffin/jarvis-voice/commit/5fe5b2e8015669cd44f9db52726f569c03661417))
* **server:** don't report the LLM down while a session starts ([2274d99](https://github.com/lordmuffin/jarvis-voice/commit/2274d99357657664b3e3b907ff285c64509f4182))

## [0.30.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.29.0...server-v0.30.0) (2026-10-31)


### Features

* **scripts:** add a probe that localises LLM path stalls ([6d960bd](https://github.com/lordmuffin/jarvis-voice/commit/6d960bd9210e0a124729ee2ec82f2b358d4a58ef))
* **scripts:** add an LLM stall probe and record the cause ([2217b2e](https://github.com/lordmuffin/jarvis-voice/commit/2217b2e39ea032857d8f90fd3da2784a9f07a786))

## [0.29.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.28.0...server-v0.29.0) (2026-10-31)


### Features

* **server:** hear requests spoken to Jarvis during a recording ([a5ae3cd](https://github.com/lordmuffin/jarvis-voice/commit/a5ae3cd51030ad958338cc975f16632eb8d7e06f))
* **server:** speak requests to Jarvis during a recording ([79d9181](https://github.com/lordmuffin/jarvis-voice/commit/79d91814bd11f85628c3a080838157e15a66ca89))
* **server:** start a Pi Durable session as an approved action ([0fd2415](https://github.com/lordmuffin/jarvis-voice/commit/0fd2415b77d9b09cb3ae4c40aa4c9a77767c78b0))
* **server:** tell a request to Jarvis from talk about Jarvis ([88abeab](https://github.com/lordmuffin/jarvis-voice/commit/88abeabd161e0b1d7294c976b8e844ba1da1264a))
* **server:** user isolation tests, soft delete, trash retention and backups ([92f3023](https://github.com/lordmuffin/jarvis-voice/commit/92f30239048b2a78b82578107bacefae7339f1a5))
* **web:** review a spoken Pi session, and turn spoken requests on for lab ([9eada65](https://github.com/lordmuffin/jarvis-voice/commit/9eada65e4b080a684587e23d947d05415869640a))


### Bug Fixes

* **server:** close the recorder's stdout pipe when capture is cancelled ([4f145d1](https://github.com/lordmuffin/jarvis-voice/commit/4f145d1d3695299acc5818005bc29b72db0d858c))
* **server:** close the recorder's stdout pipe when capture is cancelled ([5e3180d](https://github.com/lordmuffin/jarvis-voice/commit/5e3180d33a0cde83321640349b264ea3d5242af5))
* **server:** renumber soft-delete migration to 0017 and restore the backup commands ([94b0f03](https://github.com/lordmuffin/jarvis-voice/commit/94b0f03b41748ac5d9069bdb5f9b723173e6ee0f))
* **server:** wait for the copilot cycle to be mid-call instead of a fixed nap ([d9b19d5](https://github.com/lordmuffin/jarvis-voice/commit/d9b19d5e552657931d40addbfcee1ac317e6c983))


### Documentation

* diarizer sidecar contract and the Phase 0 benchmark ([2a5e4c3](https://github.com/lordmuffin/jarvis-voice/commit/2a5e4c3f6994e402b34a3358e227e25287ef311c))

## [0.28.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.27.0...server-v0.28.0) (2026-10-31)


### Features

* driving mode (hands-free capture trigger, mic recovery, durable markers) ([6dbddbf](https://github.com/lordmuffin/jarvis-voice/commit/6dbddbf9c84139c63494c606ae74de0fad4e2ebe))
* local-only gate and restricted sessions for work calls (task 6) ([a89f745](https://github.com/lordmuffin/jarvis-voice/commit/a89f7453fa24b0e2d453b776f08e03fc96c6700f))
* **protocol:** speaker_update message, sent only to clients that ask for it ([7b3eb11](https://github.com/lordmuffin/jarvis-voice/commit/7b3eb11163e2c42678e5dbbfe97e340c0436990f))
* **server:** action proposal schema and server-owned validation ([c2b9f6b](https://github.com/lordmuffin/jarvis-voice/commit/c2b9f6bd23b5311b07c88997d737a985a55e983f))
* **server:** capture daemon with control socket and local-only transport ([0fb23a2](https://github.com/lordmuffin/jarvis-voice/commit/0fb23a229368df58d3d16d4607d35cbbb31df3ea))
* **server:** client config, tail renderer and network-import guard ([b29e6e0](https://github.com/lordmuffin/jarvis-voice/commit/b29e6e0b83d39a45854e4457d961bd6218cecc77))
* **server:** client outbox ([721a3ca](https://github.com/lordmuffin/jarvis-voice/commit/721a3ca941c73b035913b7249c7770392945c2ff))
* **server:** copilot actions with explicit approval ([9100ef5](https://github.com/lordmuffin/jarvis-voice/commit/9100ef597fe91088d3501173594b93590a4adc19))
* **server:** copilot and finalizer file action proposals for review ([ad83c31](https://github.com/lordmuffin/jarvis-voice/commit/ad83c31cf17e9ae9e70c797f3fa784dad64749b9))
* **server:** diarize a finished session and label who said what ([4e6455b](https://github.com/lordmuffin/jarvis-voice/commit/4e6455bb0bca14b1ee1cab716ef9d1d6161251fb))
* **server:** enrol a voice once and be recognised in later sessions ([6ed3039](https://github.com/lordmuffin/jarvis-voice/commit/6ed3039ece3548d62a156d45e7652216d5040c35))
* **server:** enrol a voice once and be recognised in later sessions ([e55765d](https://github.com/lordmuffin/jarvis-voice/commit/e55765dd9d4a12abcadbb911d9da5861ad8957b0))
* **server:** execute approved tasks and vault appends as merged PRs ([aad43cd](https://github.com/lordmuffin/jarvis-voice/commit/aad43cd0b900ebb4d9c8927934e9406e3aa566f9))
* **server:** headless Linux capture client ([e1f132a](https://github.com/lordmuffin/jarvis-voice/commit/e1f132a702552ac248226e91e2a813ead45854b4))
* **server:** jarvis-live capture start|stop|status|tail, systemd unit and installer ([7d6d20f](https://github.com/lordmuffin/jarvis-voice/commit/7d6d20faa192dbddf35ccdda6fb13e475889cdfe))
* **server:** keep a dropped producer's session alive and store markers once ([1f21a40](https://github.com/lordmuffin/jarvis-voice/commit/1f21a4060bafe3669862707b129e984b6d37d815))
* **server:** live-path metrics, latency SLO alerts and per-session timing ([546c0da](https://github.com/lordmuffin/jarvis-voice/commit/546c0dafb664ca0bb8149b93204ad0368460c0a2))
* **server:** metrics port in the deploy manifests and a Grafana dashboard ([3cc0d8d](https://github.com/lordmuffin/jarvis-voice/commit/3cc0d8d6645d4c3c9e56190c4a3525e083e664ee))
* **server:** parec/pw-record capture for the Linux client ([175e1fa](https://github.com/lordmuffin/jarvis-voice/commit/175e1fa4cb53de953f92606cf4064f5586e67a1a))
* **server:** per-session timing summary in the final note ([94dca9b](https://github.com/lordmuffin/jarvis-voice/commit/94dca9beca8aca1d24753982dc22ded98d57f804))
* **server:** post approved PR comments with the GitHub App ([b6ec12e](https://github.com/lordmuffin/jarvis-voice/commit/b6ec12e6f121d18e1579d581399aa50cc065727a))
* **server:** Prometheus metrics for the live path ([8de634e](https://github.com/lordmuffin/jarvis-voice/commit/8de634e688fdadf59d9bc04d2911cda4970e9a5a))
* **server:** provisional speaker labels while a session streams ([fe4cd00](https://github.com/lordmuffin/jarvis-voice/commit/fe4cd0079fc7728a0a3a7c5c8877dfffeaf86da6))
* **server:** provisional speaker labels while a session streams ([92800ee](https://github.com/lordmuffin/jarvis-voice/commit/92800ee2d3931e323c3e4ea9ae96566168b011fc))
* **server:** report how many proposed actions the owner accepts ([7bc8bc1](https://github.com/lordmuffin/jarvis-voice/commit/7bc8bc138491e6caf1c716d66644fa2c2f2f6412))
* **server:** restricted sessions for work calls, and a way to lift them ([1f0cc15](https://github.com/lordmuffin/jarvis-voice/commit/1f0cc15d74d28b8bd7264bee823c532fff53652c))
* **server:** resumable producer transport for the Linux client ([b39bb80](https://github.com/lordmuffin/jarvis-voice/commit/b39bb804e1616a46010dd173783c54179ef0cf36))
* **server:** review queue and execution gate for action proposals ([8573420](https://github.com/lordmuffin/jarvis-voice/commit/85734204e3be9290c555febc7b6168cb1ef04651))
* **server:** scheduled Gotify reminders from approved actions ([b81a153](https://github.com/lordmuffin/jarvis-voice/commit/b81a153a7ee255ad32d3e75d0cd55c25c633f682))
* **server:** SLO monitor alerts once on a sustained latency breach ([9a0ae3e](https://github.com/lordmuffin/jarvis-voice/commit/9a0ae3e7961b159ef09412c78514e397eab26d3c))
* **server:** speaker diarization at finalize, with a speaker_update protocol message ([f4e49b8](https://github.com/lordmuffin/jarvis-voice/commit/f4e49b8527641f8a2c32f8d0bc80607774f58995))
* **web:** review and approve proposed actions on the session page ([8fd659b](https://github.com/lordmuffin/jarvis-voice/commit/8fd659b95f8ea6dad38f037f540f10f128a68025))


### Bug Fixes

* restore main and the local-only guarantees from the [#214](https://github.com/lordmuffin/jarvis-voice/issues/214) review ([6538f3a](https://github.com/lordmuffin/jarvis-voice/commit/6538f3a1600cbfff4066fcd0b6bf379a0afb7d26))
* **server:** capture reports no audio honestly and survives long runtime dirs ([3d194cc](https://github.com/lordmuffin/jarvis-voice/commit/3d194cc701443dd61118d3c5b4ae94091302e2f1))
* **server:** capture tail --session keeps only wire fields of stored segments ([c001df2](https://github.com/lordmuffin/jarvis-voice/commit/c001df265f9b19818ce675acfc8c63f804e77584))
* **server:** classify speaker_update in the client conformance test ([8996175](https://github.com/lordmuffin/jarvis-voice/commit/8996175153045eb600c9ac7e52e0a20b3205d30b))
* **server:** drop unused sqlalchemy.false import ([83b116c](https://github.com/lordmuffin/jarvis-voice/commit/83b116c6613d6853cf81e27b3ee80f2c8d6bfc84))
* **server:** keep a session live in the SLO e2e until the alert fires ([bcdd1fc](https://github.com/lordmuffin/jarvis-voice/commit/bcdd1fc57537a3b678a75591729a0b11ca889d1a))
* **server:** keep a session live in the SLO e2e until the alert fires ([f19cf37](https://github.com/lordmuffin/jarvis-voice/commit/f19cf3712bf974665938f2aa6d6d66fd277a2867))
* **server:** lift a restriction under the note lock, once the session has finished ([726de55](https://github.com/lordmuffin/jarvis-voice/commit/726de554aee39229d1b2c9cee9b7ac65240d6e2d))
* **server:** put the migrations back in one line ([6063114](https://github.com/lordmuffin/jarvis-voice/commit/6063114739a71a6d494b010ea5cd49f858208f3d))
* **server:** renumber speaker_profiles to 0016 and restore the speakers router import ([1eb110e](https://github.com/lordmuffin/jarvis-voice/commit/1eb110e32d970bd8aaf568c60013f4637cb7e062))
* **server:** renumber speakers migration after main's 0011/0012 ([7d05ac6](https://github.com/lordmuffin/jarvis-voice/commit/7d05ac607c243afa9fbd2754f2b2d37ba7a85f15))
* **server:** restore diarization wiring and renumber the speakers migration after merging main ([2bbfa75](https://github.com/lordmuffin/jarvis-voice/commit/2bbfa75381e86958cd17fbc16856d490764469e1))
* **server:** restore SegmentRow speaker columns lost in merge ([de0d7cd](https://github.com/lordmuffin/jarvis-voice/commit/de0d7cd0ce7baf27a9d3c18ed3c452051507ca2c))

## [0.27.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.26.1...server-v0.27.0) (2026-10-30)


### Features

* **server:** close work items when their PR merges on Forgejo ([c68e875](https://github.com/lordmuffin/jarvis-voice/commit/c68e8752140c5f24e0b36a0a46ddbafdb3cea6c1))
* **server:** close work items when their PR merges on Forgejo ([af49bfb](https://github.com/lordmuffin/jarvis-voice/commit/af49bfb4bfc00c88712f65beea6643c9b513c772))

## [0.26.1](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.26.0...server-v0.26.1) (2026-10-30)


### Bug Fixes

* **server:** skip the reasoning pass for the final note ([7aba8d9](https://github.com/lordmuffin/jarvis-voice/commit/7aba8d9a49bafe977d7961d7dd63dca540fd0953))
* **server:** skip the reasoning pass for the final note ([15c0c50](https://github.com/lordmuffin/jarvis-voice/commit/15c0c5023476f00bb9601228b4cf48dff9097f08))

## [0.26.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.25.0...server-v0.26.0) (2026-10-24)


### Features

* **server:** report how far a transcription is in session processing ([c3a1afd](https://github.com/lordmuffin/jarvis-voice/commit/c3a1afdf4689dfae074cafeab4c36964ad18341a))
* show transcription progress as a percentage ([cc98eb1](https://github.com/lordmuffin/jarvis-voice/commit/cc98eb19623cc95492aadcbeac33b94b3857d3f8))

## [0.25.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.24.0...server-v0.25.0) (2026-10-24)


### Features

* force "Transcribe & summarize" on a session, with a live processing indicator ([cc01f4e](https://github.com/lordmuffin/jarvis-voice/commit/cc01f4ef122e22e4ae0da997cce966824b639385))
* **server:** per-session processing state and a force-process endpoint ([99e7713](https://github.com/lordmuffin/jarvis-voice/commit/99e77130c3d3848111abc426b69f8f8bcc2911aa))


### Bug Fixes

* Actions tab lists the note's actions; copy summary and actions ([d61de3f](https://github.com/lordmuffin/jarvis-voice/commit/d61de3ffc685660e45fc0d3ff69e186a6511b27b))
* **server:** list a finished note's actions and decisions in the session's copilot ([7fb7e5f](https://github.com/lordmuffin/jarvis-voice/commit/7fb7e5f115c6b1f0d37afe409fd7660506a050f6))


### Documentation

* **server:** document processing state and POST .../process ([4517dbd](https://github.com/lordmuffin/jarvis-voice/commit/4517dbd6516e9e7ebaf6989cd37678a74196c393))

## [0.24.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.23.0...server-v0.24.0) (2026-10-24)


### Features

* forward homelab questions to Pi Durable's jarvis session ([f1fca41](https://github.com/lordmuffin/jarvis-voice/commit/f1fca41a6a8cff9e97e1eb4e13b82c0e4b112728))

## [0.23.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.22.0...server-v0.23.0) (2026-10-24)


### Features

* **android:** Wear OS companion with watch-to-phone sync ([1af3d89](https://github.com/lordmuffin/jarvis-voice/commit/1af3d897c611e4f6a3a90bb8803ab8d866423b6c))
* **server:** tag uploads with a source and make upload retries idempotent ([4072d1e](https://github.com/lordmuffin/jarvis-voice/commit/4072d1e8e965b8de7b23de5fcb936f7a09e7a7dd))

## [0.22.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.21.0...server-v0.22.0) (2026-10-20)


### Miscellaneous Chores

* **server:** Synchronize server and web versions

## [0.21.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.20.1...server-v0.21.0) (2026-10-20)


### Miscellaneous Chores

* **server:** Synchronize server and web versions

## [0.20.1](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.20.0...server-v0.20.1) (2026-10-20)


### Documentation

* **server:** note that OBS's fragmented MP4s upload as audio too ([9f1d65b](https://github.com/lordmuffin/jarvis-voice/commit/9f1d65b4e5a06acebd8c0d39c2d83ea4a4511733))
* **server:** note that OBS's fragmented MP4s upload as audio too ([14881be](https://github.com/lordmuffin/jarvis-voice/commit/14881beae9f555c34e09c03f1c433b761a7f07f6))

## [0.20.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.19.1...server-v0.20.0) (2026-10-20)


### Documentation

* **server:** note that the dashboard uploads only a video's audio ([5417bca](https://github.com/lordmuffin/jarvis-voice/commit/5417bca7a91d0d7c82ef9bae04d09eeed55867cc))
* **server:** note that the dashboard uploads only a video's audio ([a99709c](https://github.com/lordmuffin/jarvis-voice/commit/a99709c795a99c09f2e40a66bcb4aa1ca6f322d8))

## [0.19.1](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.19.0...server-v0.19.1) (2026-10-15)


### Bug Fixes

* **server:** read the family's shared apps list so the ▦ switcher shows ([d877e09](https://github.com/lordmuffin/jarvis-voice/commit/d877e09a2e2c34fac84552bee13e28a8c00b6fc7))
* **server:** read the family's shared apps list so the ▦ switcher shows ([f1a4bbd](https://github.com/lordmuffin/jarvis-voice/commit/f1a4bbde9f7b8fe793aac63f5ef00c96e449d6b8))

## [0.19.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.18.1...server-v0.19.0) (2026-10-15)


### Features

* **server,web:** add the Instrument family switcher ([087e48d](https://github.com/lordmuffin/jarvis-voice/commit/087e48d414e7a6b88d903bf686634364cab89a3d))
* **server,web:** add the Instrument family switcher ([2ce862e](https://github.com/lordmuffin/jarvis-voice/commit/2ce862e7cd3d2d2fdfc7acf1c6a0a7798bee769e))

## [0.18.1](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.18.0...server-v0.18.1) (2026-10-14)


### Bug Fixes

* align copy and vocabulary with the Instrument design system ([492b090](https://github.com/lordmuffin/jarvis-voice/commit/492b0906ddf2fae45a3e25d340fb9e36637a1dcb))
* **web,server:** align copy with Instrument vocabulary ([1c44e92](https://github.com/lordmuffin/jarvis-voice/commit/1c44e921e4953f508900dd17b9e62731c4bb6f5d))

## [0.18.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.17.0...server-v0.18.0) (2026-10-14)


### Features

* **server:** upload recorded files and process them like live sessions ([7c58ea5](https://github.com/lordmuffin/jarvis-voice/commit/7c58ea588e8397e4d418bb1b4598e64bb3b06dcd))
* upload recordings and process them like live sessions ([7872130](https://github.com/lordmuffin/jarvis-voice/commit/787213077af68e00111566f7ae1e05746584f04e))


### Bug Fixes

* **server:** don't fail when the producer being replaced is already gone ([bffff7e](https://github.com/lordmuffin/jarvis-voice/commit/bffff7ea1616c6b4ce0ce769d11af9f1d61072d6))

## [0.17.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.16.0...server-v0.17.0) (2026-10-12)


### Features

* **web:** show the server's version next to the user name ([e93f949](https://github.com/lordmuffin/jarvis-voice/commit/e93f94930d2d9f60cc8d037a08959a98f9c4eff3))
* **web:** show the server's version next to the user name ([ec485fd](https://github.com/lordmuffin/jarvis-voice/commit/ec485fdcf26567ed244d53a3f687e9eee4ddb13d))

## [0.16.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.15.0...server-v0.16.0) (2026-10-12)


### Features

* **server:** publish notes to the vault's AI Output inbox using its template ([99ddd11](https://github.com/lordmuffin/jarvis-voice/commit/99ddd1144abb937094f7b6bee3766a2397efa372))
* **server:** publish notes to the vault's AI Output inbox using its template ([72cc8fe](https://github.com/lordmuffin/jarvis-voice/commit/72cc8fe720340277f758023c812191fc0c2752f9))
* **server:** unattended dispatch runs that ask instead of stalling, and steerable follow-ups ([1cce02d](https://github.com/lordmuffin/jarvis-voice/commit/1cce02d234d4d5880917157b804516798010dd12))
* **server:** unattended dispatch runs that ask instead of stalling, and steerable follow-ups ([d298550](https://github.com/lordmuffin/jarvis-voice/commit/d2985502a579ffe4691f04cd95b80c63f9b49969))


### Bug Fixes

* **server:** let lab dispatch reach its sandbox repo ([b0bdd3c](https://github.com/lordmuffin/jarvis-voice/commit/b0bdd3cb6dc408699fabeeeb21b5084eabdfc129))
* **server:** let lab dispatch reach its sandbox repo ([1811bd4](https://github.com/lordmuffin/jarvis-voice/commit/1811bd4866a3a6b5cd4b39a5f7281c6cc0f4b100))
* **server:** only an upper-case NEEDS INPUT marker with questions asks the owner ([b7cd976](https://github.com/lordmuffin/jarvis-voice/commit/b7cd976fd7a4e1447bc87a82e74bb6b5453f5973))


### Documentation

* unattended dispatch runs and follow-up runs ([6bba3b8](https://github.com/lordmuffin/jarvis-voice/commit/6bba3b80d3a72ffdb2796d49b77e2bc35bd6cf8b))

## [0.15.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.14.0...server-v0.15.0) (2026-10-12)


### Features

* **deploy:** fence, RBAC and mirrors for dispatch; lab dispatches to its sandbox ([5c464bf](https://github.com/lordmuffin/jarvis-voice/commit/5c464bf94fc89b0522e2b3916654eafb68305f83))
* dispatch approved work items as headless Claude Code (phase b) ([66df8e8](https://github.com/lordmuffin/jarvis-voice/commit/66df8e87de7456196766d6a421b7c90cc69f6292))
* **server:** dispatch API, status on work items, and startup wiring ([412571a](https://github.com/lordmuffin/jarvis-voice/commit/412571a79d329a422b23366c29687af672a56fa6))
* **server:** Kubernetes calls for dispatch and reading a run's outcome ([944edd0](https://github.com/lordmuffin/jarvis-voice/commit/944edd045d90233af26dec415831261e24cdb9ad))
* **server:** mint per-run GitHub App tokens for one repo ([44df7e1](https://github.com/lordmuffin/jarvis-voice/commit/44df7e1e311c00159e8f51a8339f23f7d094dcdc))
* **server:** queue, run and track dispatches of approved work items ([d40e8e7](https://github.com/lordmuffin/jarvis-voice/commit/d40e8e7dd525187d75a659c2282ca658a203e0ae))
* **server:** the dispatch runner image: prepare, claude, push ([5d011d1](https://github.com/lordmuffin/jarvis-voice/commit/5d011d10065cf3005ae1ed82083462e4a323907b))
* **server:** the Job and Secret a dispatch runs as ([01ceda3](https://github.com/lordmuffin/jarvis-voice/commit/01ceda3ecac67219490dcc1ae07f6b2f5e8f8cd8))
* **web:** run approved work items in Claude Code and follow the run ([47c64aa](https://github.com/lordmuffin/jarvis-voice/commit/47c64aa8f4738d99421afdf84aa6c411b11db18c))


### Bug Fixes

* **server:** a misconfigured dispatch stays off instead of crashing ([04b5d44](https://github.com/lordmuffin/jarvis-voice/commit/04b5d442760a0349241f23672aca52870ce6e059))


### Documentation

* dispatch as built, settings, the lab fence and one-time setup ([188e711](https://github.com/lordmuffin/jarvis-voice/commit/188e7110b741a28cf2bf8960b62646f631bc51cd))

## [0.14.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.13.0...server-v0.14.0) (2026-10-12)


### Features

* copilot work items as reviewable Claude Code prompts (phase a) ([8cb7c71](https://github.com/lordmuffin/jarvis-voice/commit/8cb7c71555668b5fc502c5c12ee256b8b1a2be5a))
* **server:** turn spoken ideas into reviewable Claude Code prompts ([3fe9c88](https://github.com/lordmuffin/jarvis-voice/commit/3fe9c88ab76872b9e2a5ffbaa37bb89c496e0137))
* **web:** work item review queue with copy-to-clipboard ([a70b7c6](https://github.com/lordmuffin/jarvis-voice/commit/a70b7c6feb486b6d4f9463107f436e8fc44ce00c))

## [0.13.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.12.0...server-v0.13.0) (2026-10-11)


### Features

* **server:** move the lab channel to live.lab.apj.dev ([c8ec639](https://github.com/lordmuffin/jarvis-voice/commit/c8ec63963b2ff728504ec23b3fffaad2a3aeb294))
* **server:** move the lab channel to live.lab.apj.dev ([2e1cd18](https://github.com/lordmuffin/jarvis-voice/commit/2e1cd181255caedfe7af78064808beb61c4859b4))

## [0.12.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.11.0...server-v0.12.0) (2026-10-11)


### Features

* **server:** promote live channel to live.apj.dev ([7b61b02](https://github.com/lordmuffin/jarvis-voice/commit/7b61b02a7f68c625cfe431ebca9530cb24edb0ef))
* **server:** promote live channel to live.apj.dev ([122483a](https://github.com/lordmuffin/jarvis-voice/commit/122483a8f88f570dcfe99554fb83a5d67eb60de5))

## [0.11.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.10.1...server-v0.11.0) (2026-10-11)


### Features

* **server:** lab release channel ahead of live ([66853a6](https://github.com/lordmuffin/jarvis-voice/commit/66853a6eb72cfe9d0d8ea74fa2622dac6fe59057))
* **server:** lab release channel ahead of live ([58b7c91](https://github.com/lordmuffin/jarvis-voice/commit/58b7c91eaeda4a70765155479c19a9d1d98009a4))

## [0.10.1](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.10.0...server-v0.10.1) (2026-10-11)


### Bug Fixes

* **server,android:** fix Pocket-ID admin group name and say which account sign-in refused ([e813152](https://github.com/lordmuffin/jarvis-voice/commit/e813152c72f42dfe75fe5d7b0f9df1a22e576c69))
* **server,android:** say which account Jarvis Live refused at sign-in ([dc74a90](https://github.com/lordmuffin/jarvis-voice/commit/dc74a90676414ce798b9e54f017b1b91233bfa63))
* **server:** log the groups a refused sign-in actually had ([25e3839](https://github.com/lordmuffin/jarvis-voice/commit/25e3839a2b24abf04c302e9d57e0c82ecdce9ac7))
* **server:** use the Pocket-ID group "admins", not "homelab-admins" ([7c1be50](https://github.com/lordmuffin/jarvis-voice/commit/7c1be50468927c056504198c4654324452355edd))

## [0.10.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.9.0...server-v0.10.0) (2026-10-11)


### Features

* **server:** deploy jarvis-live from this repo via Flux ([8fe9dcd](https://github.com/lordmuffin/jarvis-voice/commit/8fe9dcddcf3fc73d58c46780dd49aeb77adb1d40))
* **server:** deploy jarvis-live from this repo via Flux ([66ed2ef](https://github.com/lordmuffin/jarvis-voice/commit/66ed2ef697eb73c3bbc1f3fbf9f641c8f333d683))

## [0.9.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.8.0...server-v0.9.0) (2026-10-11)


### Features

* publish, merge and manage Jarvis Live notes in git (capture parity) ([8bb86f0](https://github.com/lordmuffin/jarvis-voice/commit/8bb86f04d5eab973822e1d949d47b5e5d6f632b1))
* **server:** allow several Pocket-ID groups to sign in ([8533608](https://github.com/lordmuffin/jarvis-voice/commit/85336087adbe26a491ce530a2e7c07b09a805cc3))
* **server:** allow several Pocket-ID groups to sign in ([f8cb28b](https://github.com/lordmuffin/jarvis-voice/commit/f8cb28b00979c44a1b2ba14f686daf66d1f0f22f))
* **server:** publish notes to the vault repo, edit and regenerate them ([0e70d62](https://github.com/lordmuffin/jarvis-voice/commit/0e70d6220ae0355ce290875c31f95e352e88cc92))

## [0.8.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.7.2...server-v0.8.0) (2026-10-11)


### Features

* multiple users with Pocket-ID sign-in ([23fbd10](https://github.com/lordmuffin/jarvis-voice/commit/23fbd10e48aa1bd06524d57aae47cc337e103ef7))
* **server:** users, Pocket-ID sign-in and per-user sessions ([43e7ab5](https://github.com/lordmuffin/jarvis-voice/commit/43e7ab53500ea8f01aac5c2069c8d859f8d28b8d))


### Documentation

* **server:** Pocket-ID setup, users and the owner account ([a8427de](https://github.com/lordmuffin/jarvis-voice/commit/a8427de51c028c4a9b80adb84ef49ee4b3be74d5))

## [0.7.2](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.7.1...server-v0.7.2) (2026-10-10)


### Bug Fixes

* Live tab crash on Android and phone sessions missing from the web dashboard ([9e79195](https://github.com/lordmuffin/jarvis-voice/commit/9e791957999a8ede809497bb25c976cba30fcacf))
* **server:** let every device view every session ([93c2ad9](https://github.com/lordmuffin/jarvis-voice/commit/93c2ad9b022661d6cf8d1a60a5f496734b531428))

## [0.7.1](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.7.0...server-v0.7.1) (2026-10-10)


### Bug Fixes

* **server:** never issue device tokens that start with "-" ([00829ca](https://github.com/lordmuffin/jarvis-voice/commit/00829ca06caea9f3f3bfa82c8521e5bf082622a9))
* **server:** never issue device tokens that start with "-" ([90c6297](https://github.com/lordmuffin/jarvis-voice/commit/90c62973c13f06522508e08670e207d559923ed2))

## [0.7.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.6.0...server-v0.7.0) (2026-10-10)


### Features

* **server:** session rename, copilot auto-naming, live/offline status ([9c889bd](https://github.com/lordmuffin/jarvis-voice/commit/9c889bd77404389e50006becca25d5da13ab17a0))
* **server:** session rename, copilot auto-naming, live/offline status ([7cb72ea](https://github.com/lordmuffin/jarvis-voice/commit/7cb72eaa2b9986fc71bf4ecaa23a5f2fb633de7b))

## [0.6.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.5.0...server-v0.6.0) (2026-10-10)


### Features

* **server:** optional startup migrations; accept plain postgresql:// URLs ([2495ada](https://github.com/lordmuffin/jarvis-voice/commit/2495adace236a4adfc10aa913e717bf3d8027fa8))
* **server:** optional startup migrations; accept plain postgresql:// URLs ([acb278c](https://github.com/lordmuffin/jarvis-voice/commit/acb278ca31f1551ce888c25d79e0194f3d3e01ff))

## [0.5.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.4.0...server-v0.5.0) (2026-10-10)


### Features

* **server:** expose markers and final note in session detail ([382ea2c](https://github.com/lordmuffin/jarvis-voice/commit/382ea2cefc0b1d5cd94d2820482d214c4fa2183d))
* **server:** serve the web dashboard with SPA fallback ([22dbca4](https://github.com/lordmuffin/jarvis-voice/commit/22dbca48df2c6ff23263045821ae1bde48845046))
* **web:** add viewer dashboard ([39b88ed](https://github.com/lordmuffin/jarvis-voice/commit/39b88edc9e64def4f89ab1daa86856b479c917fc))
* **web:** add viewer dashboard (Phase C3) ([65afcbb](https://github.com/lordmuffin/jarvis-voice/commit/65afcbb48605078184f5c42955b99e46479ef154))

## [0.4.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.3.0...server-v0.4.0) (2026-10-09)


### Features

* **server:** add image build, GitOps bump, release notifications and release train ([3414b81](https://github.com/lordmuffin/jarvis-voice/commit/3414b815e7eb1c1ead540bca4fbbf2f3b64b21a8))
* **server:** copilot loop, vault context, final note and Gotify notifications ([78110f8](https://github.com/lordmuffin/jarvis-voice/commit/78110f844b229c7c48f3dbb2b55404bf7c40ad94))
* **server:** copilot loop, vault context, final note and Gotify notifications ([49c3663](https://github.com/lordmuffin/jarvis-voice/commit/49c3663d3260447282c4e72be3389734e2a70665))
* **server:** ship pipeline (image, GitOps bump, Gotify notifications) ([7519dcc](https://github.com/lordmuffin/jarvis-voice/commit/7519dcc1e7e65ad7a95042a2ff12d5835dafc9d3))


### Bug Fixes

* **server:** install jarvis_live non-editable in the image ([b8077c9](https://github.com/lordmuffin/jarvis-voice/commit/b8077c9f431ca9a1a396cd686f0864aeb16b125c))
* **server:** install jarvis_live non-editable in the image ([49f9d74](https://github.com/lordmuffin/jarvis-voice/commit/49f9d742daee69a3b8dcf73b242bb9697a609808))

## [0.3.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.2.0...server-v0.3.0) (2026-10-09)


### Features

* **server:** jarvis-live core service (auth, session REST, WS ingest, VAD, tiered STT) ([2819bb8](https://github.com/lordmuffin/jarvis-voice/commit/2819bb8cc25b3db23ced7162e8e9eb96df96c1cf))
* **server:** jarvis-live core service (Phase A2) ([d7594d8](https://github.com/lordmuffin/jarvis-voice/commit/d7594d8b3f9fdaa58fcf93fe7555d4df5689c213))

## [0.2.0](https://github.com/lordmuffin/jarvis-voice/compare/server-v0.1.0...server-v0.2.0) (2026-10-09)


### Features

* scaffold Jarvis Live (protocol, server, CI, release-please) ([f608c33](https://github.com/lordmuffin/jarvis-voice/commit/f608c335df3a436abf1182339d81e9db5ee1da36))
* scaffold Jarvis Live protocol, server, CI and release automation ([269ce76](https://github.com/lordmuffin/jarvis-voice/commit/269ce76e18ca644646a5afb11fea81ee27de2ee7))
* **server:** enforce 20-200 ms frame payload; fixture now 640 bytes ([3bfe610](https://github.com/lordmuffin/jarvis-voice/commit/3bfe610f0b0870a00c666c73a054b8e409847aef))
