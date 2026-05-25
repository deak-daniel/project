export type HouseViewModel = {
  area: number, 
  bedrooms: number,
  bathrooms: number,
  stories: number,
  hasMainroad: boolean,
  hasGuestroom: boolean,
  hasBasement: boolean
  hasHotwaterheating: boolean,
  hasAirconditioning: boolean,
  parking: number,
  prefarea: boolean,
  furnishingStatus: number,
}

export type ModelResponse = {
    input_data: HouseViewModel,
    prediction: number
}

export type ClientStateValues = {
    house?: HouseViewModel,
    response: ModelResponse
}

export type ClientState = {
    data: ClientStateValues[]
}