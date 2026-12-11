import { PageHeader } from "@/components/PageHeader";
import { Shell } from "@/components/Shell";

export default function ProfilePage() {
  return <Shell><PageHeader eyebrow="User Profile" title="Account and preferences" description="Authentication and workspace settings are ready to be connected to a production identity provider." /><section className="card"><h2>Local development</h2><p>No authenticated user is configured. Production deployments should enable Supabase Auth or an equivalent provider.</p></section></Shell>;
}
