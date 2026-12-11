import Link from "next/link";
import { PageHeader } from "@/components/PageHeader";
import { Shell } from "@/components/Shell";

export default function Home() {
  return (
    <Shell>
      <section className="hero">
        <div>
          <div className="eyebrow">Turn Gameplay into Intelligence</div>
          <h1>Esports analysis with evidence, not guesses.</h1>
          <p>
            Analyze BGMI and PUBG gameplay, preserve timestamped evidence, and calculate
            deterministic statistics from verified events.
          </p>
          <Link className="button" href="/analyzer">Analyze gameplay</Link>
        </div>
      </section>
      <section className="grid grid-3">
        <article className="card"><div className="stat accent">01</div><h2>Ingest</h2><p>Upload authorized video or submit a supported HTTP(S) source.</p></article>
        <article className="card"><div className="stat purple">02</div><h2>Verify</h2><p>Every event carries a timestamp, extraction method, confidence, and evidence level.</p></article>
        <article className="card"><div className="stat">03</div><h2>Calculate</h2><p>Stats are derived in deterministic Python functions with explicit missing-data handling.</p></article>
      </section>
    </Shell>
  );
}
