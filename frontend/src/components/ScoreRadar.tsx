import {
  PolarAngleAxis,
  PolarGrid,
  PolarRadiusAxis,
  Radar,
  RadarChart,
  ResponsiveContainer,
  Tooltip,
} from "recharts";
import type { MatchingResult } from "../types";

const LABELS: { key: keyof MatchingResult; label: string }[] = [
  { key: "technical_score", label: "Teknik" },
  { key: "experience_score", label: "Deneyim" },
  { key: "project_score", label: "Proje" },
  { key: "soft_skill_score", label: "Soft" },
  { key: "education_score", label: "Eğitim" },
  { key: "language_score", label: "Dil" },
];

export function ScoreRadar({ result }: { result: MatchingResult }) {
  const data = LABELS.map(({ key, label }) => ({
    metric: label,
    skor: Number(result[key] ?? 0),
  }));

  return (
    <div className="radarCard">
      <h3 className="radarTitle">Yetkinlik haritası</h3>
      <div className="radarChartWrap">
        <ResponsiveContainer width="100%" height={280}>
          <RadarChart data={data} cx="50%" cy="50%" outerRadius="78%">
            <PolarGrid stroke="rgba(148, 163, 184, 0.25)" />
            <PolarAngleAxis
              dataKey="metric"
              tick={{ fill: "#94a3b8", fontSize: 12 }}
            />
            <PolarRadiusAxis
              angle={30}
              domain={[0, 100]}
              tick={false}
              axisLine={false}
            />
            <Radar
              name="Skor"
              dataKey="skor"
              stroke="#a855f7"
              fill="url(#radarFill)"
              fillOpacity={0.45}
              strokeWidth={2}
            />
            <defs>
              <linearGradient id="radarFill" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0%" stopColor="#6366f1" />
                <stop offset="100%" stopColor="#a855f7" />
              </linearGradient>
            </defs>
            <Tooltip
              contentStyle={{
                background: "#0f172a",
                border: "1px solid rgba(99,102,241,0.35)",
                borderRadius: 10,
                color: "#e2e8f0",
              }}
              formatter={(value) => [`%${value}`, "Skor"]}
            />
          </RadarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}