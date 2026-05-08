/*
  Frontend API configuration.
  Deployment note: Set window.__API_BASE__ in the hosting environment or
  replace the placeholder with your deployed API URL.
*/

const API_BASE_URL = (typeof window !== 'undefined' && window.__API_BASE__) ? window.__API_BASE__ : 'REPLACE_WITH_API_BASE_URL';

export { API_BASE_URL };

// Usage in dashboard JavaScript:
// import { API_BASE_URL } from './js/api_config.js'
// fetch(`${API_BASE_URL}/health`)
