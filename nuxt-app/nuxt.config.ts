// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  compatibilityDate: '2024-11-01',
  devtools: { enabled: true },
  ssr: false,
  modules: [
      "@vuestic/nuxt"
  ],
  components: {
    dirs: [
      {
        path: "@vuestic-ui/components",
        global: true
      }
    ]
  }
})
