const BASE_URL = "http://localhost:8000"

const ROLE_MAP = {
    TOP: "TOP",
    JUNGLE: "JUNGLE",
    MID: "MIDDLE",
    ADC: "BOTTOM",
    SUPPORT: "UTILITY", 
};

export async function getRecommendations(riotId,role) {
    const [gameName, tagLine] = riotId.split("#");

    const backendRole = ROLE_MAP[role];

    const res = await fetch(
        `${BASE_URL}/recommendations?` +
        `gameName=${encodeURIComponent(gameName)}` +
        `&tagLine=${encodeURIComponent(tagLine)}` +
        `&role=${encodeURIComponent(backendRole)}`
    );


if (!res.ok) {
    const text = await res.text();
    throw new Error(text || "Failed to fetch recommendations");
}

return res.json();
}