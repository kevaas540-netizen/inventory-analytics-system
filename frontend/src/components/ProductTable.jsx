export default function ProductTable({ products, onDelete }) {
  return (
    <div className="overflow-hidden rounded-lg border border-slate-200 bg-white shadow-sm">
      <div className="overflow-x-auto">
        <table className="w-full text-left text-sm">
          <thead className="bg-slate-100 text-slate-600">
            <tr>
              <th className="px-4 py-3">Producto</th>
              <th className="px-4 py-3">Categoria</th>
              <th className="px-4 py-3">Stock</th>
              <th className="px-4 py-3">Minimo</th>
              <th className="px-4 py-3">Precio</th>
              <th className="px-4 py-3">Proveedor</th>
              <th className="px-4 py-3">Accion</th>
            </tr>
          </thead>
          <tbody>
            {products.map((product) => (
              <tr key={product.id} className="border-t border-slate-100">
                <td className="px-4 py-3 font-medium text-slate-900">{product.name}</td>
                <td className="px-4 py-3">{product.category}</td>
                <td className={product.is_low_stock ? "px-4 py-3 font-bold text-red-600" : "px-4 py-3"}>
                  {product.current_stock}
                </td>
                <td className="px-4 py-3">{product.minimum_stock}</td>
                <td className="px-4 py-3">${product.price.toFixed(2)}</td>
                <td className="px-4 py-3">{product.supplier}</td>
                <td className="px-4 py-3">
                  <button onClick={() => onDelete(product.id)} className="rounded-md bg-red-50 px-3 py-1 font-semibold text-red-700">
                    Eliminar
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
