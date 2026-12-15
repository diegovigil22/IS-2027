package es.uniovi.converter

import android.os.Bundle
import android.util.Log
import android.view.View
import android.widget.EditText
import android.widget.TextView
import androidx.activity.enableEdgeToEdge
import androidx.activity.viewModels
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat

class MainActivity : AppCompatActivity() {

    private val viewModel: MainViewModel by viewModels()

    private lateinit var editTextEuros: EditText
    private lateinit var editTextDollars: EditText
    private lateinit var textViewExchangeRate: TextView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        enableEdgeToEdge()
        setContentView(R.layout.activity_main)

        editTextEuros = findViewById(R.id.editTextEuros)
        editTextDollars = findViewById(R.id.editTextDollars)
        textViewExchangeRate = findViewById(R.id.textViewExchangeRate)

        ViewCompat.setOnApplyWindowInsetsListener(
            findViewById(R.id.main)
        ) { v, insets ->
            val systemBars = insets.getInsets(
                WindowInsetsCompat.Type.systemBars()
            )

            v.setPadding(
                systemBars.left,
                systemBars.top,
                systemBars.right,
                systemBars.bottom
            )

            insets
        }

        Log.d("MainActivity", "onCreate ejecutado")

        viewModel.exchangeRate.observe(this) { info ->
            textViewExchangeRate.text = if (info.date == null) {
                getString(
                    R.string.exchange_rate_initial,
                    info.rate.toString()
                )
            } else {
                getString(
                    R.string.exchange_rate_current,
                    info.rate.toString(),
                    info.date
                )
            }

            Log.d(
                "MainActivity",
                "Cambio mostrado: ${info.rate}. Fecha: ${info.date}"
            )
        }

        viewModel.fetchExchangeRate()
    }

    fun onClickToDollars(view: View) {
        val factor = viewModel.exchangeRate.value?.rate ?: 1.16

        convert(editTextEuros, editTextDollars, factor)
    }

    fun onClickToEuros(view: View) {
        val factor = viewModel.exchangeRate.value?.rate ?: 1.16

        convert(editTextDollars, editTextEuros, 1.0 / factor)
    }

    private fun convert(
        source: EditText,
        destination: EditText,
        factor: Double
    ) {
        val text = source.text.toString()
        val value = text.toDoubleOrNull()

        if (value == null) {
            destination.setText("")
            return
        }

        destination.setText((value * factor).toString())
    }
}