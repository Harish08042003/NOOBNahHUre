import { PageHeader } from "@/components/PageHeader";
import { Shell } from "@/components/Shell";

export default function PrivacyPage() {
  return <Shell><PageHeader eyebrow="Legal" title="Privacy Policy" description="This draft explains the intended data-handling policy and must be reviewed before launch." /><article className="card"><p>Uploaded media is processed only for the requested analysis. Production deployments must provide a retention policy, deletion controls, consent notices, and regional compliance review before accepting user data.</p></article></Shell>;
}
