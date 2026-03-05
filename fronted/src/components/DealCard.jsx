export default function DealCard({ deal }) {
  return (
    <div className="glass-card p-3 mt-2">
      <p>
        Сделка #{deal.id} — Продукт: {deal.product_id} — Статус: {deal.status} — Цена: ${deal.price}
      </p>
    </div>
  );
}
