import { Thermometer, TrendingUp, TrendingDown, Droplets, MapPin } from 'lucide-react';

export default function StatsPanel({ summary }) {
  if (!summary) return null;

  const stats = [
    {
      icon: Thermometer,
      label: 'Temp. Promedio',
      value: `${summary.avg_temperature}°`,
      className: 'warm',
    },
    {
      icon: TrendingUp,
      label: 'Maxima',
      value: `${summary.max_temperature}°`,
      subtitle: summary.hottest_city,
      className: 'hot',
    },
    {
      icon: TrendingDown,
      label: 'Minima',
      value: `${summary.min_temperature}°`,
      subtitle: summary.coldest_city,
      className: 'cold',
    },
    {
      icon: Droplets,
      label: 'Humedad Prom.',
      value: `${summary.avg_humidity}%`,
    },
    {
      icon: MapPin,
      label: 'Ciudades',
      value: summary.total_cities,
    },
  ];

  return (
    <section>
      <div className="section-title">
        <TrendingUp size={16} />
        <span>Estadisticas Globales</span>
      </div>
      <div className="stats-panel">
        {stats.map((stat, index) => (
          <div key={index} className="stat-card">
            <div className="stat-card-header">
              <stat.icon size={18} />
              <span>{stat.label}</span>
            </div>
            <div className={`stat-card-value ${stat.className || ''}`}>
              {stat.value}
            </div>
            {stat.subtitle && (
              <div className="stat-card-subtitle">{stat.subtitle}</div>
            )}
          </div>
        ))}
      </div>
    </section>
  );
}
