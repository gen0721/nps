import { motion } from "framer-motion";
import ProductCard from "../components/ProductCard.jsx";

export default function Home() {
  const products = [
    { id: 1, title: "Game Account", price: 10 },
    { id: 2, title: "CS:GO Skin", price: 25 },
    { id: 3, title: "Steam Wallet", price: 50 },
  ];

  return (
    <div>
      <h1 className="text-3xl text-neon font-bold mb-6">Marketplace</h1>
      <div>
        {products.map((p) => (
          <ProductCard key={p.id} product={p} />
        ))}
      </div>
    </div>
  );
}
