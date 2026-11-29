import type { Diagnosis, Mandi } from '../types/mrs';
export const diagnoses: Diagnosis[] = [
 { crop_species:'solanum_lycopersicum',organ_detected:'leaf',primary_diagnosis:{name:'Early blight (Alternaria solani)',confidence:.94},secondary_co_infection:['Two-spotted spider mite'],severity_quantitation:{infected_roi_count:7,lesion_coverage_pct:18.5,stage:'Tier 2 · Moderate'},image_quality_flags:{blur_score:.08,lighting_variance:.12,bg_complexity:.21},sample:'Sample A · Early blight + spider mite'},
 { crop_species:'solanum_lycopersicum',organ_detected:'leaf',primary_diagnosis:{name:'Leaf spot · preventive stage',confidence:.91},secondary_co_infection:[],severity_quantitation:{infected_roi_count:3,lesion_coverage_pct:9,stage:'Tier 1 · Mild'},image_quality_flags:{blur_score:.06,lighting_variance:.09,bg_complexity:.18},sample:'Sample B · Mild leaf spot'},
 { crop_species:'solanum_lycopersicum',organ_detected:'leaf',primary_diagnosis:{name:'Late blight (Phytophthora infestans)',confidence:.97},secondary_co_infection:['High humidity · 88%'],severity_quantitation:{infected_roi_count:16,lesion_coverage_pct:42,stage:'Tier 3 · Severe'},image_quality_flags:{blur_score:.04,lighting_variance:.15,bg_complexity:.27},sample:'Sample C · Severe late blight'},
 { crop_species:'solanum_lycopersicum',organ_detected:'leaf',primary_diagnosis:{name:'Uncertain · image quality low',confidence:.58},secondary_co_infection:[],severity_quantitation:{infected_roi_count:0,lesion_coverage_pct:0,stage:'Retake advised'},image_quality_flags:{blur_score:.68,lighting_variance:.72,bg_complexity:.45},sample:'Sample D · Blur / harsh glare',qualityPrompt:true}
];
export const mandis: Mandi[] = [
 {name:'Trichy',min:1800,modal:2400,max:2950,arrival_date:'2026-11-29',distance:24,freight:55,commission:80},
 {name:'Madanapalle',min:2100,modal:2850,max:3400,arrival_date:'2026-11-29',distance:86,freight:32,commission:105},
 {name:'Kolar',min:2300,modal:3050,max:3600,arrival_date:'2026-11-28',distance:138,freight:28,commission:115}
];
export const forecast = [{day:'Today',rain:0,humidity:67,wind:11},{day:'Mon',rain:0,humidity:62,wind:9},{day:'Tue',rain:2,humidity:78,wind:14},{day:'Wed',rain:8,humidity:86,wind:19},{day:'Thu',rain:0,humidity:70,wind:12}];
