import { useEffect, useState } from "react";
import axios from "axios";

export default function Admin({ adminId }) {
  const [users, setUsers] = useState([]);

  useEffect(() => {
    axios.get(`http://localhost:8000/admin/users?admin_id=${adminId}`)
      .then(res => setUsers(res.data));
  }, []);

  const refund = (dealId) => {
    axios.post(`http://localhost:8000/admin/refund/${dealId}?admin_id=${adminId}`)
      .then(res => alert(res.data.status));
  };

  return (
    <div>
      <h1 className="text-3xl text-neon font-bold">Админ панель</h1>
      <h2 className="mt-4 text-xl font-semibold">Пользователи</h2>
      {users.map(u => (
        <div key={u.id} className="glass-card p-4 mb-2">
          <p>{u.username} — Баланс: ${u.balance}</p>
          <button onClick={() => refund(u.id)} className="buy-btn mt-2">Возврат сделки</button>
        </div>
      ))}
    </div>
  );
}
