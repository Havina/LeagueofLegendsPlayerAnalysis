import { useState } from "react";
import { getRecommendations } from "./api";

function getChampionImage(champion) {
  return `https://ddragon.leagueoflegends.com/cdn/img/champion/loading/${champion}_0.jpg`;
}

/* ---------- main app ---------- */
export default function App() {
  const [riotId, setRiotId] = useState("");
  const [role, setRole] = useState("MID");
  const [error, setError] = useState("");
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);

  async function handleSubmit(e) {
    e.preventDefault();

    if (!riotId.includes("#")) {
      setError("Please enter a valid Riot ID (e.g. Name#NA1)");
      return;
    }

    setError("");
    setLoading(true);
    setResponse(null);

    try {
      const data = await getRecommendations(riotId, role);
      setResponse(data);
    } catch (err) {
      setError(err.message || "Failed to fetch recommendations");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-gray-900 text-white font-sans selection:bg-blue-500 selection:text-white">
      <div className="max-w-6xl mx-auto p-6">
        <Header />

        <main className="mt-8">
          <Form
            riotId={riotId}
            setRiotId={setRiotId}
            role={role}
            setRole={setRole}
            error={error}
            onSubmit={handleSubmit}
          />

          {loading && (
            <div className="mt-10 text-center">
              <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500 mx-auto mb-4"></div>
              <p className="text-gray-400">Analyzing match history...</p>
            </div>
          )}

          {response && Array.isArray(response.recommendations) && (
            <div className="mt-12">
              <div className="flex items-end justify-between mb-6">
                <h2 className="text-2xl font-bold text-white">
                  Recommended Champions
                </h2>
                <p className="text-gray-400 text-sm">
                  Analyzed <span className="text-blue-400 font-bold">{response.matches_analyzed}</span> recent games
                </p>
              </div>

              {/*New Grid Layout with Art Cards */}
              <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                {response.recommendations.map((champ, i) => (
                  <div
                    key={i}
                    className="relative group overflow-hidden rounded-xl bg-gray-800 border border-gray-700 hover:border-blue-500 transition-all duration-300 shadow-lg hover:shadow-blue-500/20"
                  >
                    {/* Background Image with Dark Overlay */}
                    <div className="absolute inset-0 z-0">
                      <img
                        src={getChampionImage(champ.champion)}
                        alt={champ.champion}
                        className="w-full h-full object-cover object-top opacity-50 group-hover:opacity-70 group-hover:scale-105 transition-all duration-500"
                      />
                      <div className="absolute inset-0 bg-gradient-to-t from-gray-900 via-gray-900/60 to-transparent" />
                    </div>

                    {/* Card Content */}
                    <div className="relative z-10 p-5 flex flex-col justify-end h-64">
                      <div className="flex justify-between items-end">
                        <div>
                          <h3 className="text-3xl font-bold text-white tracking-wide drop-shadow-md">
                            {champ.champion}
                          </h3>
                          <span className="inline-block mt-2 text-xs font-bold px-2 py-0.5 rounded bg-blue-600 text-white shadow-sm">
                            {champ.role}
                          </span>
                        </div>

                        <div className="text-right">
                          <p className="text-4xl font-black text-blue-400 drop-shadow-sm">
                            {Math.round(champ.predicted_winrate * 100)}%
                          </p>
                          <p className="text-xs text-gray-300 uppercase tracking-wider font-semibold opacity-80">
                            Win Rate
                          </p>
                        </div>
                      </div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </main>
      </div>
    </div>
  );
}

/* header */
function Header() {
  return (
    <header className="border-b border-gray-800 pb-6">
      <h1 className="text-4xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-blue-600">
        League Recommender
      </h1>
      <p className="text-gray-400 mt-2 text-lg">
        AI-powered suggestions based on your playstyle
      </p>
    </header>
  );
}

/* form  */
function Form({ riotId, setRiotId, role, setRole, error, onSubmit }) {
  return (
    <form
      onSubmit={onSubmit}
      className="bg-gray-800/50 backdrop-blur-sm p-8 rounded-2xl border border-gray-700 shadow-xl max-w-xl"
    >
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="md:col-span-2">
          <label className="block text-sm font-semibold text-gray-300 mb-2">
            Riot ID
          </label>
          <input
            type="text"
            value={riotId}
            onChange={(e) => setRiotId(e.target.value)}
            placeholder="SummonerName#NA1"
            className="w-full p-3 rounded-lg bg-gray-900 border border-gray-600 text-white placeholder-gray-500 focus:outline-none focus:border-blue-500 focus:ring-1 focus:ring-blue-500 transition-all"
          />
          <p className="text-xs text-gray-500 mt-1.5 ml-1">
            Example: Faker#KR1
          </p>
        </div>

        <div className="md:col-span-2">
          <label className="block text-sm font-semibold text-gray-300 mb-2">
            Preferred Role
          </label>
          <select
            value={role}
            onChange={(e) => setRole(e.target.value)}
            className="w-full p-3 rounded-lg bg-gray-900 border border-gray-600 text-white focus:outline-none focus:border-blue-500 focus:ring-1 focus:ring-blue-500 transition-all appearance-none cursor-pointer"
          >
            <option value="TOP">Top Lane</option>
            <option value="JUNGLE">Jungle</option>
            <option value="MID">Mid Lane</option>
            <option value="ADC">Bot Lane (ADC)</option>
            <option value="SUPPORT">Support</option>
          </select>
        </div>
      </div>

      {error && (
        <div className="mt-4 p-3 bg-red-900/30 border border-red-800 rounded text-red-300 text-sm">
           {error}
        </div>
      )}

      <button
        type="submit"
        className="w-full mt-6 bg-gradient-to-r from-blue-600 to-blue-700 hover:from-blue-500 hover:to-blue-600 text-white font-bold py-3 px-6 rounded-lg transition-all transform hover:scale-[1.02] shadow-lg hover:shadow-blue-500/25"
      >
        Get Recommendations
      </button>
    </form>
  );
}