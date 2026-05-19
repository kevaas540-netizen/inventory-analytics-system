export default function MetricCard({ label, value, tone = "default" }) {
  const tones = {
    default: "border-slate-200 bg-white",
    alert: "border-red-200 bg-red-50",
    good: "border-emerald-200 bg-emerald-50",
    info: "border-blue-200 bg-blue-50"
  };

  return (
    <div className={`rounded-lg border p-4 shadow-sm ${tones[tone]}`}>
      <p className="text-sm text-slate-500">{label}</p>
      <p className="mt-2 text-2xl font-bold text-slate-900">{value}</p>
    </div>
  );
}
