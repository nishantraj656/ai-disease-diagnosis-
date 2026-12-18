
import { useEffect, useState } from "react";
import {
  getConfusionMatrix,
  type ConfusionMatrixResponse,
} from "../services/api";

interface Props {
  model: string;
  title: string;
}

export default function ConfusionMatrixHeatmap({ model, title }: Props) {
  const [data, setData] = useState<ConfusionMatrixResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    setLoading(true);
    setError("");
    setData(null);

    getConfusionMatrix(model)
      .then(setData)
      .catch(() => setError("Unable to load confusion matrix."))
      .finally(() => setLoading(false));
  }, [model]);

  if (loading) return <p>Loading {title} heatmap...</p>;
  if (error) return <p className="error-message">{error}</p>;
  if (!data) return null;

  const maxValue = Math.max(...data.matrix.flat(), 1);

  return (
    <section className="content-card heatmap-card">
      <h3>{title} — Confusion Matrix</h3>
      <p className="heatmap-note">
        Rows: Actual disease | Columns: Predicted disease
      </p>

      <div className="heatmap-scroll">
        <table className="heatmap-table">
          <thead>
            <tr>
              <th>Actual / Predicted</th>
              {data.labels.map((label) => (
                <th key={label} title={label}>{label}</th>
              ))}
            </tr>
          </thead>

          <tbody>
            {data.matrix.map((row, rowIndex) => (
              <tr key={data.labels[rowIndex]}>
                <th>{data.labels[rowIndex]}</th>
                {row.map((value, columnIndex) => {
                  const intensity = value / maxValue;
                  return (
                    <td
                      key={`${rowIndex}-${columnIndex}`}
                      title={`${data.labels[rowIndex]} → ${data.labels[columnIndex]}: ${value}`}
                      style={{
                        backgroundColor:
                          value === 0
                            ? "#f3f5f7"
                            : `rgba(22, 135, 125, ${0.12 + intensity * 0.88})`,
                        color: intensity > 0.45 ? "#ffffff" : "#18313a",
                      }}
                    >
                      {value}
                    </td>
                  );
                })}
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
