import { getVisitorLocation } from '@/data/api'

const greetingsByCountry = {
  ET: {
    morning: { local: "ጤና ይስጥልኝ", english: "Good Morning" },
    midday: { local: "ሰላም", english: "Hello" },
    afternoon: { local: "ሰላም", english: "Good Afternoon" },
    evening: { local: "መልካም ምሽት", english: "Good Evening" },
  },
  JP: {
    morning: { local: "おはようございます", english: "Good Morning" },
    midday: { local: "こんにちは", english: "Hello" },
    afternoon: { local: "こんにちは", english: "Good Afternoon" },
    evening: { local: "こんばんは", english: "Good Evening" },
  },
  CN: {
    morning: { local: "早上好", english: "Good Morning" },
    midday: { local: "你好", english: "Hello" },
    afternoon: { local: "下午好", english: "Good Afternoon" },
    evening: { local: "晚上好", english: "Good Evening" },
  },
  KR: {
    morning: { local: "좋은 아침이에요", english: "Good Morning" },
    midday: { local: "안녕하세요", english: "Hello" },
    afternoon: { local: "안녕하세요", english: "Good Afternoon" },
    evening: { local: "좋은 저녁이에요", english: "Good Evening" },
  },
  DE: {
    morning: { local: "Guten Morgen", english: "Good Morning" },
    midday: { local: "Hallo", english: "Hello" },
    afternoon: { local: "Guten Tag", english: "Good Afternoon" },
    evening: { local: "Guten Abend", english: "Good Evening" },
  },
  FR: {
    morning: { local: "Bonjour", english: "Good Morning" },
    midday: { local: "Salut", english: "Hello" },
    afternoon: { local: "Bon après-midi", english: "Good Afternoon" },
    evening: { local: "Bonsoir", english: "Good Evening" },
  },
  ES: {
    morning: { local: "Buenos días", english: "Good Morning" },
    midday: { local: "Hola", english: "Hello" },
    afternoon: { local: "Buenas tardes", english: "Good Afternoon" },
    evening: { local: "Buenas noches", english: "Good Evening" },
  },
  IT: {
    morning: { local: "Buongiorno", english: "Good Morning" },
    midday: { local: "Ciao", english: "Hello" },
    afternoon: { local: "Buon pomeriggio", english: "Good Afternoon" },
    evening: { local: "Buonasera", english: "Good Evening" },
  },
  PT: {
    morning: { local: "Bom dia", english: "Good Morning" },
    midday: { local: "Olá", english: "Hello" },
    afternoon: { local: "Boa tarde", english: "Good Afternoon" },
    evening: { local: "Boa noite", english: "Good Evening" },
  },
  BR: {
    morning: { local: "Bom dia", english: "Good Morning" },
    midday: { local: "Olá", english: "Hello" },
    afternoon: { local: "Boa tarde", english: "Good Afternoon" },
    evening: { local: "Boa noite", english: "Good Evening" },
  },
  RU: {
    morning: { local: "Доброе утро", english: "Good Morning" },
    midday: { local: "Привет", english: "Hello" },
    afternoon: { local: "Добрый день", english: "Good Afternoon" },
    evening: { local: "Добрый вечер", english: "Good Evening" },
  },
  SA: {
    morning: { local: "صباح الخير", english: "Good Morning" },
    midday: { local: "مرحبا", english: "Hello" },
    afternoon: { local: "مساء الخير", english: "Good Afternoon" },
    evening: { local: "مساء الخير", english: "Good Evening" },
  },
  AE: {
    morning: { local: "صباح الخير", english: "Good Morning" },
    midday: { local: "مرحبا", english: "Hello" },
    afternoon: { local: "مساء الخير", english: "Good Afternoon" },
    evening: { local: "مساء الخير", english: "Good Evening" },
  },
  IN: {
    morning: { local: "सुप्रभात", english: "Good Morning" },
    midday: { local: "नमस्ते", english: "Hello" },
    afternoon: { local: "नमस्कार", english: "Good Afternoon" },
    evening: { local: "शुभ संध्या", english: "Good Evening" },
  },
  NL: {
    morning: { local: "Goedemorgen", english: "Good Morning" },
    midday: { local: "Hallo", english: "Hello" },
    afternoon: { local: "Goedemiddag", english: "Good Afternoon" },
    evening: { local: "Goedenavond", english: "Good Evening" },
  },
  GR: {
    morning: { local: "Καλημέρα", english: "Good Morning" },
    midday: { local: "Γεια σου", english: "Hello" },
    afternoon: { local: "Καλό απόγευμα", english: "Good Afternoon" },
    evening: { local: "Καλησπέρα", english: "Good Evening" },
  },
  TR: {
    morning: { local: "Günaydın", english: "Good Morning" },
    midday: { local: "Merhaba", english: "Hello" },
    afternoon: { local: "İyi günler", english: "Good Afternoon" },
    evening: { local: "İyi akşamlar", english: "Good Evening" },
  },
  PL: {
    morning: { local: "Dzień dobry", english: "Good Morning" },
    midday: { local: "Cześć", english: "Hello" },
    afternoon: { local: "Dzień dobry", english: "Good Afternoon" },
    evening: { local: "Dobry wieczór", english: "Good Evening" },
  },
  SE: {
    morning: { local: "God morgon", english: "Good Morning" },
    midday: { local: "Hej", english: "Hello" },
    afternoon: { local: "God eftermiddag", english: "Good Afternoon" },
    evening: { local: "God kväll", english: "Good Evening" },
  },
  TH: {
    morning: { local: "สวัสดีตอนเช้า", english: "Good Morning" },
    midday: { local: "สวัสดี", english: "Hello" },
    afternoon: { local: "สวัสดีตอนบ่าย", english: "Good Afternoon" },
    evening: { local: "สวัสดีตอนเย็น", english: "Good Evening" },
  },
  VN: {
    morning: { local: "Chào buổi sáng", english: "Good Morning" },
    midday: { local: "Xin chào", english: "Hello" },
    afternoon: { local: "Chào buổi chiều", english: "Good Afternoon" },
    evening: { local: "Chào buổi tối", english: "Good Evening" },
  },
  ID: {
    morning: { local: "Selamat pagi", english: "Good Morning" },
    midday: { local: "Halo", english: "Hello" },
    afternoon: { local: "Selamat sore", english: "Good Afternoon" },
    evening: { local: "Selamat malam", english: "Good Evening" },
  },
  PH: {
    morning: { local: "Magandang umaga", english: "Good Morning" },
    midday: { local: "Kumusta", english: "Hello" },
    afternoon: { local: "Magandang hapon", english: "Good Afternoon" },
    evening: { local: "Magandang gabi", english: "Good Evening" },
  },
  KE: {
    morning: { local: "Habari ya asubuhi", english: "Good Morning" },
    midday: { local: "Jambo", english: "Hello" },
    afternoon: { local: "Habari ya mchana", english: "Good Afternoon" },
    evening: { local: "Habari ya jioni", english: "Good Evening" },
  },
  NG: {
    morning: { local: "E kaaro", english: "Good Morning" },
    midday: { local: "Bawo ni", english: "Hello" },
    afternoon: { local: "E kaasan", english: "Good Afternoon" },
    evening: { local: "E kaale", english: "Good Evening" },
  },
  IL: {
    morning: { local: "בוקר טוב", english: "Good Morning" },
    midday: { local: "שלום", english: "Hello" },
    afternoon: { local: "צהריים טובים", english: "Good Afternoon" },
    evening: { local: "ערב טוב", english: "Good Evening" },
  },
  DEFAULT: {
    morning: { local: "Good Morning", english: "Good Morning" },
    midday: { local: "Hello", english: "Hello" },
    afternoon: { local: "Good Afternoon", english: "Good Afternoon" },
    evening: { local: "Good Evening", english: "Good Evening" },
  },
  US: {
    morning: { local: "Good Morning", english: "Good Morning" },
    midday: { local: "Hello", english: "Hello" },
    afternoon: { local: "Good Afternoon", english: "Good Afternoon" },
    evening: { local: "Good Evening", english: "Good Evening" },
  },
  GB: {
    morning: { local: "Good Morning", english: "Good Morning" },
    midday: { local: "Hello", english: "Hello" },
    afternoon: { local: "Good Afternoon", english: "Good Afternoon" },
    evening: { local: "Good Evening", english: "Good Evening" },
  },
  CA: {
    morning: { local: "Good Morning", english: "Good Morning" },
    midday: { local: "Hello", english: "Hello" },
    afternoon: { local: "Good Afternoon", english: "Good Afternoon" },
    evening: { local: "Good Evening", english: "Good Evening" },
  },
  AU: {
    morning: { local: "Good Morning", english: "Good Morning" },
    midday: { local: "Hello", english: "Hello" },
    afternoon: { local: "Good Afternoon", english: "Good Afternoon" },
    evening: { local: "Good Evening", english: "Good Evening" },
  },
  MX: {
    morning: { local: "Buenos días", english: "Good Morning" },
    midday: { local: "Hola", english: "Hello" },
    afternoon: { local: "Buenas tardes", english: "Good Afternoon" },
    evening: { local: "Buenas noches", english: "Good Evening" },
  },
}

function getTimeCategory(hour) {
  if (hour >= 5 && hour < 10) return 'morning'
  if (hour >= 10 && hour < 12) return 'midday'
  if (hour >= 12 && hour < 17) return 'afternoon'
  if (hour >= 17 && hour < 21) return 'evening'
  return 'evening'
}

let cachedLocation = null

export async function initGreeting() {
  if (!cachedLocation) {
    try {
      const response = await getVisitorLocation()
      if (response.status === 'success') {
        cachedLocation = response.data.country_code
      }
    } catch (e) {
      cachedLocation = 'US'
    }
  }
  return getGreeting()
}

export function getGreeting() {
  const hour = new Date().getHours()
  const timeCategory = getTimeCategory(hour)
  const countryCode = cachedLocation || 'US'
  
  const countryGreetings = greetingsByCountry[countryCode] || greetingsByCountry.DEFAULT
  const greeting = countryGreetings[timeCategory]
  
  if (greeting.local !== greeting.english) {
    return `${greeting.local} / ${greeting.english}`
  }
  return greeting.local
}

export function setLocation(countryCode) {
  cachedLocation = countryCode
}

export function getRandomGreeting() {
  const hour = new Date().getHours()
  const timeCategory = getTimeCategory(hour)
  const countries = Object.keys(greetingsByCountry).filter(k => k !== 'DEFAULT')
  const randomCountry = countries[Math.floor(Math.random() * countries.length)]
  const greeting = greetingsByCountry[randomCountry][timeCategory]
  return greeting.local
}
