const BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';
export function getToken(){return localStorage.getItem('accessToken')}
export async function api(path,{method='GET',body,auth=true}={}){
 const headers={'Content-Type':'application/json'}; if(auth&&getToken()) headers.Authorization=`Bearer ${getToken()}`;
 const response=await fetch(`${BASE}${path}`,{method,headers,body:body?JSON.stringify(body):undefined});
 const data= response.status===204?null:await response.json().catch(()=>({detail:'Unexpected server response'}));
 if(!response.ok){const msg=typeof data==='object'?Object.entries(data).map(([k,v])=>`${k}: ${Array.isArray(v)?v.join(', '):typeof v==='string'?v:JSON.stringify(v)}`).join(' | '):'Request failed'; throw new Error(msg||`HTTP ${response.status}`)} return data;
}
