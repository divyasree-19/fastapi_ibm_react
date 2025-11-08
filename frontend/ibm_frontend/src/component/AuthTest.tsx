import { useState } from "react";
import { apiPost } from "../utils/api";
import { apiUrls } from "../utils/apiUrls";

function AuthTest() {

const [username, setUsername] = useState("");
const [apiKey, setApiKey] = useState("");
const [result, setResult] = useState("");
const [token, setToken] = useState("");

const handleAuth = async () => {
   
    try {
      const data = { username, api_key: apiKey };
      const res = await apiPost(apiUrls.validateAuth, data);

       // If your backend returns a token like { access_token: "xyz" } or { token: "xyz" }
      const receivedToken = res?.access_token || res?.token || null;

      
       if (receivedToken) {
        console.log("✅ Authentication success. Token:", receivedToken);
        setToken(receivedToken);
        setResult("Authentication successful!");
        window.alert("IBM Classic API authentication successful!");
      } else {
        console.warn("⚠️ No token received in response:", res);
        setResult("Authenticated but no token received!");
      }

      // Clear input fields
      setUsername("");
      setApiKey("");
    } 
      catch (err) {
      console.error(err);
      setResult("Authentication failed or server not reachable");
       window.alert(" Authentication failed or server not reachable!");
    }
  };


return(
<div className="container-fluid text-center p-2">
  <h2>IBM Classic API Auth Test</h2>

   <div className="mb-2">

      <label  className="form-label">Email address: </label>
      <input
        type="text"
        // className="form-control" 
        placeholder="Username"
        value={username}
        onChange={(e) => setUsername(e.target.value)}
      /><br /><br />


      <label  className="form-label">Api Key: </label>
      <input
        type="password"
        // className="form-control" 
        placeholder="API Key"
        value={apiKey}
        onChange={(e) => setApiKey(e.target.value)}
      /><br /><br />


      <button  className="btn btn-primary"onClick={handleAuth}>Validate Credentials</button>
      <pre>{result}</pre>

         {token && (
          <div className="alert alert-success mt-2">
            Token: <code>{token}</code>
          </div>
        )}

  </div>

</div>
    )
}

export default AuthTest;
