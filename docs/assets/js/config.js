/*
  WEB-U site configuration.
  Fill in these values to switch features on. Anything left empty stays hidden:
  the site never shows a fake email, phone number, social account or price.
*/
window.WEBU_CONFIG = {
  // Contact details
  email: "info@web-u.com",
  phone: "+1 514-998-9328",
  whatsapp: "",         // international format, digits only, e.g. "15550000000"
  bookingUrl: "",       // Calendly, Cal.com, Google appointment link, etc.

  // Where form submissions are sent (JSON POST).
  // Works with Formspree, Basin, Getform, a Make/Zapier webhook or your own CRM endpoint.
  formEndpoint: "https://api.web3forms.com/submit",
  // Web3Forms: set formEndpoint to "https://api.web3forms.com/submit" and paste the access key
  // that Web3Forms emails you (free account at web3forms.com, made with info@web-u.com).
  formKey: "f2f1632c-790f-491e-b49e-5af67d029b88",

  // Social profiles (full URLs)
  social: { instagram: "https://www.instagram.com/web_u", facebook: "https://www.facebook.com/share/1E9vu5dj6c/", linkedin: "https://www.linkedin.com/company/webtonentreprise.com/", tiktok: "", youtube: "" },

  // Package prices shown on the pricing page. Leave empty to show "Custom quote".
  // Example: starter: "From $X"
  pricing: { starter: "", business: "", ecommerce: "", premium: "", enterprise: "" },

  // Budget ranges offered in the project estimator (shown to the client as choices).
  budgets: {
    en: ["Under 2,500", "2,500 to 5,000", "5,000 to 10,000", "10,000 to 25,000", "25,000 and more", "Not sure yet"],
    "fr-CA": ["Moins de 2 500", "2 500 à 5 000", "5 000 à 10 000", "10 000 à 25 000", "25 000 et plus", "Je ne sais pas encore"],
    "es-MX": ["Menos de 2,500", "2,500 a 5,000", "5,000 a 10,000", "10,000 a 25,000", "25,000 o más", "Todavía no sé"],
    currency: "USD"
  },

  // Analytics (optional): Google Analytics 4 measurement ID, e.g. "G-XXXXXXX"
  ga4: ""
};
