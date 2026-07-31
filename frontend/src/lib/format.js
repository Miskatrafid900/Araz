export const taka = (value) =>
  `৳${Number(value).toLocaleString('en-BD', { maximumFractionDigits: 0 })}`

// Products images come back as /media/... paths; the Vite proxy forwards them.
export const mediaUrl = (path) => (path ? path : null)

export const badgeLabel = {
  new: 'New Seller',
  rising: 'Rising',
  trusted: 'Trusted',
  top: 'Top Rated',
}
