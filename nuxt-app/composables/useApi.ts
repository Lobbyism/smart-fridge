import type {Ingredient, IngredientDefinition} from "~/schemas/ingredients";
import type {Temperature} from "~/schemas/sensors";
export const defaultTimeZone = 'America/Toronto';
import dayjs from "dayjs";
import tz from "dayjs/plugin/timezone";
import utc from "dayjs/plugin/utc";
dayjs.extend(tz);
dayjs.extend(utc);
export const useApi = () => {
	const baseURL = `http://localhost:8000`;
	const fetchIngredientDefinitions = async () : Promise<IngredientDefinition[]> => {
		const { data, error } = await useFetch<IngredientDefinition[]>('/ingredients', {
			baseURL: baseURL
		})
		if (!data.value) return [];
		return data.value.map((item: any) => ({
			ingredientDefinitionId: item.ingredient_definition_id,
			name: item.name,
			minTemperature: item.min_temperature,
			maxTemperature: item.max_temperature
		}));
	}
	const fetchInventory = async (ingredientDefinitions: IngredientDefinition[]): Promise<Ingredient[]> => {
		const { data } = await useFetch<Ingredient[]>('/inventory', {
			baseURL: baseURL
		});
		if (!data.value) return [];
		return data.value
			.map((ingredient: any) => {
				const ingredientDefinition = ingredientDefinitions.find(
						(otherIngredientDefinition) => otherIngredientDefinition.ingredientDefinitionId === ingredient.ingredient_definition_id
				);
				if (ingredientDefinition) {
					return {
						ingredientId: ingredient.ingredient_id,
						ingredientDefinitionId: ingredientDefinition.ingredientDefinitionId,
						name: ingredient.name,
						expirationDate: dayjs(ingredient.expiration_date),
						addedDate: dayjs(ingredient.added_date),
						minTemperature: ingredientDefinition.minTemperature,
						maxTemperature: ingredientDefinition.maxTemperature,
					};
				}
				return undefined;
			})
			.filter((item: any): item is Ingredient => item !== undefined);
	};
	const fetchTemperatures = async () : Promise<Temperature[]> => {
		const { data } = await useFetch<Temperature[]>('/sensors/temperatures', {
			baseURL: baseURL
		})
		if (!data.value) return [];
		return data.value.map((item: any) => ({
			sensor_type: item.sensor_type,
			temperature: item.temperature,
			timestamp: dayjs(item.timestamp),
		}))
	}
	return {
		fetchInventory,
		fetchIngredientDefinitions,
		fetchTemperatures
	}
}