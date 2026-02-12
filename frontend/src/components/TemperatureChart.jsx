import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell } from 'recharts';
import { BarChart3 } from 'lucide-react';

function getBarColor(temp) {
  if (temp >= 30) return '#ef4444';
  if (temp >= 25) return '#f59e0b';
  if (temp >= 20) return '#eab308';
  if (temp >= 15) return '#22c55e';
  if (temp >= 10) return '#06b6d4';
  return '#3b82f6';
}

const CustomTooltip = ({ active, payload, label }) => {
  if (active && payload && payload.length) {
    return (
      <div style={{
        background: '#1e293b',
        border: '1px solid #475569',
        borderRadius: '8px',
        padding: '12px',
        boxShadow: '0 4px 6px -1px rgba(0, 0, 0, 0.3)',
      }}>
        <p style={{ color: '#f1f5f9', fontWeight: 600, marginBottom: '4px' }}>
          {label}
        </p>
        <p style={{ color: '#94a3b8', fontSize: '14px' }}>
          Temperatura: <span style={{ color: getBarColor(payload[0].value), fontWeight: 600 }}>
            {payload[0].value}°C
          </span>
        </p>
      </div>
    );
  }
  return null;
};

export default function TemperatureChart({ weatherData }) {
  if (!weatherData || weatherData.length === 0) return null;

  const chartData = weatherData
    .map(item => ({
      city: item.city_name,
      temperature: Math.round(item.temperature * 10) / 10,
    }))
    .sort((a, b) => b.temperature - a.temperature);

  return (
    <section className="chart-container">
      <div className="chart-header">
        <BarChart3 size={20} />
        <h2>Comparativa de Temperaturas</h2>
      </div>
      <div className="chart-wrapper">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart
            data={chartData}
            margin={{ top: 20, right: 30, left: 20, bottom: 60 }}
          >
            <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
            <XAxis
              dataKey="city"
              stroke="#94a3b8"
              fontSize={12}
              tickLine={false}
              axisLine={{ stroke: '#475569' }}
              angle={-45}
              textAnchor="end"
              height={60}
            />
            <YAxis
              stroke="#94a3b8"
              fontSize={12}
              tickLine={false}
              axisLine={{ stroke: '#475569' }}
              tickFormatter={(value) => `${value}°`}
              domain={['dataMin - 5', 'dataMax + 5']}
            />
            <Tooltip content={<CustomTooltip />} cursor={{ fill: 'rgba(59, 130, 246, 0.1)' }} />
            <Bar dataKey="temperature" radius={[4, 4, 0, 0]} maxBarSize={60}>
              {chartData.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={getBarColor(entry.temperature)} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </section>
  );
}
