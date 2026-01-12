import type {Dayjs} from "dayjs";
export interface Temperature {
	sensor_type: "temperature";
	temperature: number;
	timestamp: Dayjs;
}