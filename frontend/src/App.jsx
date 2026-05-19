import { useEffect, useState } from "react";

import { api } from "./api";
import DashboardCharts from "./components/DashboardCharts";
import Heatmap from "./components/Heatmap";
import MetricCard from "./components/MetricCard";
import MovementForm from "./components/MovementForm";
import ProductForm from "./components/ProductForm";
import ProductTable from "./components/ProductTable";

export default function App() {
  const [products, setProducts] = useState([]);
  const [movements, setMovements] = useState([]);
  const [summary, setSummary] = useState(null);
  const [dailySales, setDailySales] = useState([]);
  const [topSelling, setTopSelling] = useState([]);
  const [heatmap, setHeatmap] = useState([]);
  const [forecast, setForecast] = useState(null);
  const [status, setStatus] = useState("Cargando datos...");

  async function loadData() {
    try {
      const [
        productsData,
        movementsData,
        summaryData,
        dailySalesData,
        topSellingData,
        heatmapData,
        forecastData
      ] = await Promise.all([
        api.products(),
        api.movements(),
        api.summary(),
        api.dailySales(),
        api.topSelling(),
        api.heatmap(),
        api.forecast()
      ]);

      setProducts(productsData);
      setMovements(movementsData);
      setSummary(summaryData);
      setDailySales(dailySalesData);
      setTopSelling(topSellingData);
      setHeatmap(heatmapData);
      setForecast(forecastData);
      setStatus("Datos actualizados");
    } catch (error) {
      setStatus(error.message);
    }
  }

  useEffect(() => {
    loadData();
  }, []);

  async function createProduct(payload) {
    await api.createProduct(payload);
    await loadData();
  }

  async function deleteProduct(id) {
    await api.deleteProduct(id);
    await loadData();
  }

  async function createMovement(payload) {
    await api.createMovement(payload);
    await loadData();
  }

  async function retrainModel() {
    setStatus("Reentrenando modelo...");
    await api.retrain();
    await loadData();
  }

  return (
    <main className="mx-auto max-w-7xl px-4 py-8">
      <header className="mb-8 flex flex-col gap-4 md:flex-row md:items-end md:justify-between">
        <div>
          <p className="text-sm font-semibold uppercase text-blue-600">Inventory Analytics</p>
          <h1 className="mt-2 text-4xl font-bold tracking-tight text-slate-950">Gestion de Inventario</h1>
          <p className="mt-3 max-w-2xl text-slate-600">
            Dashboard operativo con inventario, movimientos, ventas y prediccion de demanda.
          </p>
        </div>
        <button onClick={retrainModel} className="rounded-lg bg-violet-600 px-4 py-3 font-semibold text-white shadow-sm">
          Reentrenar modelo
        </button>
      </header>

      <p className="mb-5 rounded-lg border border-slate-200 bg-white px-4 py-3 text-sm text-slate-600">{status}</p>

      <section className="mb-6 grid gap-4 md:grid-cols-4">
        <MetricCard label="Productos" value={summary?.total_products ?? 0} tone="info" />
        <MetricCard label="Valor inventario" value={`$${summary?.inventory_value ?? 0}`} tone="good" />
        <MetricCard label="Unidades en stock" value={summary?.total_stock_units ?? 0} />
        <MetricCard label="Alertas stock bajo" value={summary?.low_stock_count ?? 0} tone="alert" />
      </section>

      <section className="mb-6 grid gap-5 lg:grid-cols-2">
        <ProductForm onSubmit={createProduct} />
        <MovementForm products={products} onSubmit={createMovement} />
      </section>

      <section className="mb-6">
        <ProductTable products={products} onDelete={deleteProduct} />
      </section>

      <section className="mb-6">
        <DashboardCharts dailySales={dailySales} topSelling={topSelling} forecast={forecast} />
      </section>

      <section className="mb-6">
        <Heatmap data={heatmap} />
      </section>

      <section className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
        <h2 className="mb-4 text-lg font-bold">Ultimos movimientos</h2>
        <div className="grid gap-2">
          {movements.slice(0, 10).map((movement) => (
            <div key={movement.id} className="flex flex-col justify-between gap-2 rounded-md bg-slate-50 p-3 text-sm md:flex-row">
              <span className="font-medium">{movement.product_name}</span>
              <span>{movement.movement_type} de {movement.quantity} unidades</span>
              <span className="text-slate-500">{new Date(movement.created_at).toLocaleString()}</span>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}
