import { NextRequest, NextResponse } from "next/server"

const PROTECTED_PATHS = ["/dashboard", "/alerts", "/sensors", "/predictions"]

export function middleware(request: NextRequest) {
  const { pathname } = request.nextUrl
  const token = request.cookies.get("access_token")?.value

  const isProtected = PROTECTED_PATHS.some((p) => pathname.startsWith(p))

  if (isProtected && !token) {
    const loginUrl = new URL("/login", request.url)
    loginUrl.searchParams.set("redirect", pathname)
    return NextResponse.redirect(loginUrl)
  }

  return NextResponse.next()
}

export const config = {
  matcher: ["/dashboard/:path*", "/alerts/:path*", "/sensors/:path*", "/predictions/:path*"],
}
