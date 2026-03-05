import { motion } from "framer-motion";

export default function ProductCard({ product }) {
  return (
    <motion.div
      whileHover={{ scale: 1.08 }}
      whileTap={{ scale: 0.95 }}
      className="glass-card"
    >
      <h2 className="text-xl font-bold">{product.title}</h2>
      <p className="text-lg mt-1">${product.price}</p>
      <button className="buy-btn mt-3">Купить</button>
    </motion.div>
  );
}
