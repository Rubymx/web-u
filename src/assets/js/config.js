/*
  WEB-U site configuration.
  Fill in these values to switch features on. Anything left empty stays hidden:
  the site never shows a fake email, phone number, social account or price.
*/
window.WEBU_CONFIG = {
  // Contact details
  email: "",            // e.g. "hello@your-domain.com"
  phone: "",            // e.g. "+1 555 000 0000"
  whatsapp: "",         // international format, digits only, e.g. "15550000000"
  bookingUrl: "",       // Calendly, Cal.com, Google appointment link, etc.

  // Where form submissions are sent (JSON POST).
  // Works with Formspree, Basin, Getform, a Make/Zapier webhook or your own CRM endpoint.
  formEndpoint: "",

  // Social profiles (full URLs)
  social: { instagram: "", facebook: "", linkedin: "", tiktok: "", youtube: "" },

  // Package prices shown on the pricing page. Leave empty to show "Custom quote".
  // Example: starter: "From $X"
  pricing: { starter: "", business: "", ecommerce: "", premium: "", enterprise: "" },

  // Budget ranges offered in the project estimator (shown to the client as choices).
  budgets: {
    en: ["Under 2,500", "2,500 to 5,000", "5,000 to 10,000", "10,000 to 25,000", "25,000 and more", "Not sure yet"],
    currency: "USD"
  },

  // Analytics (optional): Google Analytics 4 measurement ID, e.g. "G-XXXXXXX"
  ga4: ""
};
