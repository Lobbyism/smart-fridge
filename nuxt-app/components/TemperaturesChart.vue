<script setup lang="ts">
import VueApexCharts from 'vue3-apexcharts'
import type {Temperature} from "~/schemas/sensors";
interface SeriesEntry {
  name: string;
  data?: {
    x: number;
    y: number;
    temperature: Temperature;
  }[]
}
const props = defineProps<{
  temperatures: Temperature[]
}>()
const emits = defineEmits(["xAxisInterval"])
const series = computed(() => {
  const seriesMap = new Map<string, SeriesEntry>()
  props.temperatures.forEach((temperature) => {
    const key = temperature.sensor_type
    const seriesEntry = seriesMap.get(key)
    if (!seriesEntry) {
      seriesMap.set(key, { name: key, data: [] })
    }
    seriesMap.get(key)?.data?.push({
      x: temperature.timestamp.valueOf(),
      y: Math.round(temperature.temperature * 100) / 100,
      temperature: temperature
    })
  })
  return Array.from(seriesMap.values())
})
const period = computed(() => {
  const timestamps = props.temperatures.map(temp => temp.timestamp.valueOf())
  return { min: Math.min(...timestamps), max: Math.max(...timestamps) }
})
</script>

<template>
  <VueApexCharts
      height="300"
      width="100%"
      :options="{
        chart: {
          type: 'line',
          events: {
            zoomed: (chartContext: any, { xaxis } : any) => emits('xAxisInterval', { minimum: xaxis.min, maximum: xaxis.max }),
            scrolled: (chartContext: any, { xaxis } : any) => emits('xAxisInterval', { minimum: xaxis.min, maximum: xaxis.max }),
          },
        },
        xaxis: {
          labels: {
            datetimeFormatter: {
              year: 'yyyy',
              month: 'MMM \'yy',
              day: 'dd MMM',
              hour: 'HH:mm',
            },
            datetimeUTC: true
          },
          type: 'datetime',
          min: period.min,
          max: period.max,
        },
        yaxis: {
          title: {
            text: 'Temperature (°C)',
          },
        },
      }"
      :series="series"
  />
</template>

<style scoped>

</style>