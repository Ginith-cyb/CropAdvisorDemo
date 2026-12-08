export type View = 'Home'|'Weather'|'Crop Advisor'|'My Farm'|'History'|'Settings';
export type Consultation = {id:string;date:string;crop:string;category:string;summary:string;question:string;language:string;status:'Demo'|'Online'|'Offline';advice:string};
export type WeatherData = {temperature:number;apparent:number;humidity:number;wind:number;precip:number;code:number;updated:string;place:string;demo?:boolean};
