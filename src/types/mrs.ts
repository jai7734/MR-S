export type Language = 'en' | 'ta' | 'te';
export type Tier = 'Free Utility' | 'Crop Season Pass' | 'Integrated Farm Pro' | 'Merchant B2B';
export type Diagnosis = { crop_species: string; organ_detected: string; primary_diagnosis: { name: string; confidence: number }; secondary_co_infection: string[]; severity_quantitation: { infected_roi_count: number; lesion_coverage_pct: number; stage: string }; image_quality_flags: { blur_score: number; lighting_variance: number; bg_complexity: number }; sample: string; qualityPrompt?: boolean };
export type Mandi = { name: string; min: number; modal: number; max: number; arrival_date: string; distance: number; freight: number; commission: number };
export type AnalyzeResponse = { diagnosis?: Diagnosis; answer?: string; confidence?: number; agents?: string[] };
