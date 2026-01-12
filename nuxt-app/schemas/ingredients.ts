import type {Dayjs} from "dayjs";
export interface IngredientDefinition {
	ingredientDefinitionId: string;
	name: string;
	maxTemperature: number;
	minTemperature: number;
}
export interface Ingredient extends IngredientDefinition {
	addedDate: Dayjs;
	expirationDate: Dayjs;
	ingredientId: string;
	name: string;
}