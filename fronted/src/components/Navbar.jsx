export default function Navbar({ setPage }) {
  return (
    <div className="flex space-x-4 mb-6">
      <button className="buy-btn" onClick={() => setPage("home")}>Главная</button>
      <button className="buy-btn" onClick={() => setPage("profile")}>Профиль</button>
      <button className="buy-btn" onClick={() => setPage("admin")}>Админ</button>
    </div>
  );
}
