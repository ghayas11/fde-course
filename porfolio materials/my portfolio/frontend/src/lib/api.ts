const configuredApiUrl = import.meta.env.PUBLIC_API_URL?.trim();

export const API_URL = configuredApiUrl?.replace(/\/+$/, "") || "";
