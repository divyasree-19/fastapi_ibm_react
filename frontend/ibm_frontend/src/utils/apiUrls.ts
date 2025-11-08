const apiBaseUrl = import.meta.env.VITE_BACKEND_API_URL 
const parseUrl = (endpoint: string) => `${apiBaseUrl}/${endpoint}`;
export const apiUrls = {
  // IBM Classic backend routes
  healthCheck: parseUrl(""),
  validateAuth: parseUrl("auth"),
  listServers: parseUrl("servers"),
};