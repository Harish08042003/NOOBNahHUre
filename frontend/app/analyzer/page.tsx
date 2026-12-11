"use client";

import { FormEvent, useState } from "react";
import { PageHeader } from "@/components/PageHeader";
import { Shell } from "@/components/Shell";

const apiBase = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export default function AnalyzerPage() {
  const [url, setUrl] = useState("");
  const [file, setFile] = useState<File | null>(null);
  const [status, setStatus] = useState("");

  async function submit(event: FormEvent) {
    event.preventDefault();
    setStatus("Creating analysis...");
    const form = new FormData();
    if (url) form.set("source_url", url);
    if (file) form.set("file", file);
    const response = await fetch(`${apiBase}/api/videos`, { method: "POST", body: form });
    if (!response.ok) {
      setStatus((await response.json()).detail ?? "Unable to create analysis.");
      return;
    }
    const video = await response.json();
    const jobResponse = await fetch(`${apiBase}/api/videos/${video.id}/jobs`, {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded" },
      body: "mode=quick",
    });
    const job = await jobResponse.json();
    setStatus(jobResponse.ok ? `Analysis job #${job.id} queued.` : job.detail);
  }

  return (
    <Shell>
      <PageHeader eyebrow="Video Analyzer" title="Analyze authorized gameplay" description="Upload a local recording or submit an HTTP(S) source. The API rejects local-network URLs and unsupported media." />
      <div className="grid grid-2">
        <form className="card" onSubmit={submit}>
          <h2>New analysis</h2>
          <label>Source URL</label>
          <input value={url} onChange={(event) => setUrl(event.target.value)} placeholder="https://..." />
          <p>or</p>
          <label>Video file</label>
          <input type="file" accept="video/mp4,video/webm,video/x-matroska,video/quicktime" onChange={(event) => setFile(event.target.files?.[0] ?? null)} />
          <button className="button" type="submit" style={{ marginTop: 16 }}>Start analysis</button>
          {status && <p className="notice">{status}</p>}
        </form>
        <section className="card">
          <h2>Evidence requirements</h2>
          <div className="timeline">
            <div className="timeline-item"><strong>Timestamp</strong><p>Every observation must identify where it appeared.</p></div>
            <div className="timeline-item"><strong>Method</strong><p>OCR, CV, telemetry, or manual correction must be recorded.</p></div>
            <div className="timeline-item"><strong>Verification</strong><p>Unverified observations never become official statistics.</p></div>
          </div>
        </section>
      </div>
    </Shell>
  );
}
