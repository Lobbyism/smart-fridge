<script setup lang="ts">
import type { Ingredient, IngredientDefinition } from './schemas/ingredients';
import type { Temperature } from './schemas/sensors';
import TemperaturesChart from "~/components/TemperaturesChart.vue";
import dayjs from "dayjs";
interface Interval {
  minimum: number | undefined;
  maximum: number | undefined;
}
const { fetchInventory, fetchIngredientDefinitions, fetchTemperatures } = useApi()
const chartInterval = ref<Interval>({ minimum: undefined, maximum: undefined })
const updateChartInterval = (updatedChartInterval: Interval) => {
  chartInterval.value = updatedChartInterval
}
const temperatures = ref<Temperature[]>(await fetchTemperatures())
const ingredientDefinitions = ref<IngredientDefinition[]>(await fetchIngredientDefinitions())
const inventory = ref<Ingredient[]>(await fetchInventory(ingredientDefinitions.value))
const filteredInventory = computed(() => {
  return inventory.value.filter((ingredient) => {
    const addedTime = ingredient.addedDate.valueOf()
    return chartInterval.value.minimum ? addedTime <= dayjs(chartInterval.value.maximum).valueOf() : true;
  });
})
interface SortingOption {
  text: string;
  value: string;
}
const columns = [
  { key: "ingredientId" },
  { key: "ingredientDefinitionId" },
  { key: "name", name: "Name", "sortable": true },
  { key: "addedDate", name: "Added date", "sortable": true },
  { key: "expirationDate", name: "Expiration date", "sortable": true },
  { key: "minTemperature", name: "Minimum temperature", "sortable": true },
  { key: "maxTemperature", name: "Maximum temperature", "sortable": true },
]
const sortingOrderOptions: SortingOption[] = [
  { text: "asc", value: "asc" },
  { text: "des", value: "desc"}
]
const sortingOrder = ref<string>(sortingOrderOptions[0].value)
const sortBy = ref<string>(columns[2].name ?? columns[2].key)
const sortByOptions = () => columns
    .map(({ name, key, sortable }) => sortable && (name || key))
    .filter(Boolean);
const sortValueBy = (option: SortingOption) => {
  if (dayjs.isDayjs(option.value)) {
    return option.value.valueOf()
  }
  return option.value
}
const getRowBind = (ingredient: Ingredient) => {
  const isExpired = ingredient.expirationDate.isBefore(dayjs())
  if (isExpired) {
    return {
      style: "background-color: #ffe5e5; color: #ff0000;",
    }
  }
  return {}
}
</script>

<template>
  <h2 class="va-h4 title">Refrigerator Temperatures</h2>
  <TemperaturesChart :temperatures="temperatures" @x-axis-interval="updateChartInterval"/>
  <div class="temperature-chart-buttons">
    <VaSelect v-model="sortBy" label="Sort by" :options="sortByOptions()" />
    <VaSelect v-model="sortingOrder" label="Sorting order" :options="sortingOrderOptions" :value-by="sortValueBy"/>
  </div>
  <h2 class="va-h4 title">Ingredients in the Refrigerator</h2>
  <VaDataTable
    v-model:sort-by="sortBy"
    v-model:sorting-order="sortingOrder"
    :items="filteredInventory"
    :columns="columns"
    :row-bind="getRowBind"
    hoverable
  />
</template>

<style>
.temperature-chart-buttons {
  display: flex;
  gap: 1rem;
}
.title {
  text-align: center;
}
</style>