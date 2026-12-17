# Firebase

Optional. The SDK and Studio work with no account and no cloud.

## Hosted Studio

Studio is deployed on Firebase Hosting (Spark plan, no billing) at https://atalla-ai-studio.web.app, with Email/Password sign-in and Cloud Firestore
(`nam5`). Signed-in users get their own workspace. **Metadata only is stored**: project names and references, pipeline revisions, dataset descriptors
(name, format, size, row count, file hash) and records of past GPU runs. Dataset rows, file paths and prompts are never uploaded. A pipeline can contain filter
values and SQL, so treat it as potentially sensitive.

Security rules deny everything by default; members are viewer or editor only through an owner-written member document; execution, evidence and GPU records
can be written only by a trusted server-side controller, never by a browser. Rules are tested on emulators (34/34) and a deployed-site test confirmed that another
user and an anonymous caller are refused, and that a browser cannot forge an evidence record.

## Local runtime and GPU

The hosted page does not run your data. Start a runtime on your computer and allow the site's origin:

```bash
atalla runtime serve --workspace DIR --allow-origin https://atalla-ai-studio.web.app
```

Then enter the printed address and token under Settings, Runtime. Your browser may ask permission to connect to a local device. The token is kept in the
tab's session storage and only loopback addresses are accepted.

GPU work happens in a notebook you start yourself (for example on marimo molab). It is **not** an always-on cloud service: a molab session is temporary, so
records of past runs are shown as history, never as a live GPU. The cloud API is not deployed because it needs a billing account.
