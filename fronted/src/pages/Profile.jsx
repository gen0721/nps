import { useEffect, useState } from "react";
import axios from "axios";
import DealCard from "../components/DealCard.jsx";

export default function Profile({ userId }) {
  const [profile, setProfile] = useState(null);

  useEffect(() => {
    axios.get(`http://localhost:8000/profile/${userId}`)
      .then(res => setProfile(res.data));
  }, []);

  if (!profile) return <p>Loading...</p>;

  return (
    <div>
      <h1 className="text-2xl text-neon font-bold">Профиль {profile.user.username}</h1>
      <p>Баланс: ${profile.user.balance}</p>

      <h2 className="mt-4 text-xl font-semibold">Сделки</h2>
      {profile.deals.map(d => <DealCard key={d.id} deal={d} />)}
    </div>
  );
}
