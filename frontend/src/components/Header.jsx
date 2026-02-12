import { Cloud, RefreshCw } from 'lucide-react';

export default function Header({ lastUpdate, onRefresh, isLoading }) {
  const formatDate = (date) => {
    if (!date) return 'No disponible';
    return new Date(date).toLocaleString('es-CL', {
      day: '2-digit',
      month: 'short',
      hour: '2-digit',
      minute: '2-digit',
    });
  };

  return (
    <header className="header">
      <div className="header-left">
        <div className="header-icon">
          <Cloud size={24} />
        </div>
        <div className="header-title">
          <h1>Weather Dashboard</h1>
          <p>Clima en tiempo real - Ciudades LATAM</p>
        </div>
      </div>
      <div className="header-right">
        <span className="last-update">
          Actualizado: {formatDate(lastUpdate)}
        </span>
        <button
          className={`refresh-btn ${isLoading ? 'loading' : ''}`}
          onClick={onRefresh}
          disabled={isLoading}
        >
          <RefreshCw size={18} />
          {isLoading ? 'Actualizando...' : 'Actualizar'}
        </button>
      </div>
    </header>
  );
}
