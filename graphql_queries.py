SEARCH_BOARDS_QUERY = """
query ($take: Int!, $skip: Int!, $category: [String!]!) {
  searchAdboards(
    take: $take
    skip: $skip
    filters: { city: "Hyderabad", adBoardCategory: $category }
  ) {
    cards {
      galleryImgs
      title
      allowPerPlayerBooking
      workspaceId
      pricePerMonth
      id
      numberOfDisplays
      adBoardCategory
      signageType
      adBoardSubCategory
      playerIds
      landmark { lat lng }
      discountedPricing { pricePerDay pricePerMonth }
      pricePerDay
      city
      targetProfile {
        audienceTypes
        avgDailyFootfall
        likelyPurchaseCategories
        affluenceTiers
      }
    }
  }
}
"""

PRICING_SLAB_QUERY = """
query ($adBoardId: String!) {
  getAdBoardPricing(adBoardId: $adBoardId) {
    basePrice
    options {
      label
      appliedRules
      days
      discountPercentage
      pricePerDay
      savings
      totalPrice
    }
  }
}
"""
