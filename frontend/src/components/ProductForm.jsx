import { useState } from "react";

const initialState = {
  name: "",
  category: "",
  current_stock: 0,
  minimum_stock: 5,
  price: 1,
  supplier: ""
};

export default function ProductForm({ onSubmit }) {
  const [form, setForm] = useState(initialState);

  function updateField(field, value) {
    setForm((current) => ({ ...current, [field]: value }));
  }

  async function handleSubmit(event) {
    event.preventDefault();
    await onSubmit({
      ...form,
      current_stock: Number(form.current_stock),
      minimum_stock: Number(form.minimum_stock),
      price: Number(form.price)
    });
    setForm(initialState);
  }

  return (
    <form onSubmit={handleSubmit} className="grid gap-3 rounded-lg border border-slate-200 bg-white p-4 shadow-sm md:grid-cols-3">
      <input placeholder="Nombre" value={form.name} onChange={(event) => updateField("name", event.target.value)} required />
      <input placeholder="Categoria" value={form.category} onChange={(event) => updateField("category", event.target.value)} required />
      <input placeholder="Proveedor" value={form.supplier} onChange={(event) => updateField("supplier", event.target.value)} required />
      <input type="number" placeholder="Stock actual" value={form.current_stock} onChange={(event) => updateField("current_stock", event.target.value)} required />
      <input type="number" placeholder="Stock minimo" value={form.minimum_stock} onChange={(event) => updateField("minimum_stock", event.target.value)} required />
      <input type="number" step="0.01" placeholder="Precio" value={form.price} onChange={(event) => updateField("price", event.target.value)} required />
      <button className="rounded-lg bg-slate-900 px-4 py-2 font-semibold text-white md:col-span-3">
        Agregar producto
      </button>
    </form>
  );
}
