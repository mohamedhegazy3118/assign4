/** @type {import('next').NextConfig} */
const nextConfig = {
  output: 'standalone',
  reactStrictMode: true,
  // Disable image optimization for Docker
  images: {
    unoptimized: true,
  },
}

module.exports = nextConfig
