import { useState } from "react";

export default function MovementForm({ products, onSubmit }) {
  const [form, setForm] = useState({
    product_id: "",
    movement_type: "salida",
    quantity: 1,
    notes: ""
  });

  function updateField(field, value) {
    setForm((current) => ({ ...current, [field]: value }));
  }

  async function handleSubmit(event) {
    event.preventDefault();
    await onSubmit({
      ...form,
      product_id: Number(form.product_id),
      quantity: Number(form.quantity)
    });
    setForm({ product_id: "", movement_type: "salida", quantity: 1, notes: "" });
  }

  return (
    <form onSubmit={handleSubmit} className="grid gap-3 rounded-lg border border-slate-200 bg-white p-4 shadow-sm md:grid-cols-4">
      <select value={form.product_id} onChange={(event) => updateField("product_id", event.target.value)} required>
        <option value="">Selecciona producto</option>
        {products.map((product) => (
          <option key={product.id} value={product.id}>{product.name}</option>
        ))}
      </select>
      <select value={form.movement_type} onChange={(event) => updateField("movement_type", event.target.value)}>
        <option value="salida">Salida</option>
        <option value="entrada">Entrada</option>
      </select>
      <input type="number" min="1" value={form.quantity} onChange={(event) => updateField("quantity", event.target.value)} required />
      <input placeholder="Notas" value={form.notes} onChange={(event) => updateField("notes", event.target.value)} />
      <button className="rounded-lg bg-blue-600 px-4 py-2 font-semibold text-white md:col-span-4">
        Registrar movimiento
      </button>
    </form>
  );
}
