export async function GET() {
  const backend = process.env.NEXT_PUBLIC_BACKEND_URL;
  const res = await fetch(backend + "/auth/google/login");
  const { auth_url } = await res.json();
  return Response.redirect(auth_url);
}
