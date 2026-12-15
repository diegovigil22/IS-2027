package es.uniovi.converter

import android.util.Log
import androidx.lifecycle.LiveData
import androidx.lifecycle.MutableLiveData
import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import kotlinx.coroutines.launch

class MainViewModel : ViewModel() {

    private val _exchangeRate = MutableLiveData(
        ExchangeRateInfo(
            rate = 1.16,
            date = null
        )
    )

    val exchangeRate: LiveData<ExchangeRateInfo> = _exchangeRate

    private var yaDescargado: Boolean = false
    private var descargando: Boolean = false

    init {
        Log.d("MainViewModel", "ViewModel creado")
    }

    fun fetchExchangeRate() {
        if (yaDescargado || descargando) {
            return
        }

        descargando = true
        Log.d("MainViewModel", "Solicitando tasa de cambio")

        viewModelScope.launch {
            try {
                val response = RetrofitClient.api.convert(
                    "EUR",
                    "USD",
                    1.0
                )

                val exchangeRateResponse = response.body()

                if (!response.isSuccessful || exchangeRateResponse == null) {
                    Log.e(
                        "MainViewModel",
                        "Error al obtener el cambio: ${response.code()}"
                    )
                    return@launch
                }

                val info = ExchangeRateInfo(
                    rate = exchangeRateResponse.rates.USD,
                    date = exchangeRateResponse.date
                )

                _exchangeRate.postValue(info)
                yaDescargado = true

                Log.d(
                    "MainViewModel",
                    "Cambio actualizado: ${info.rate}. Fecha: ${info.date}"
                )
            } catch (e: Exception) {
                Log.e(
                    "MainViewModel",
                    "Excepción al obtener el cambio",
                    e
                )
            } finally {
                descargando = false
            }
        }
    }
}