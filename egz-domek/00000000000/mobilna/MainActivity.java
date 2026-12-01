package com.example.domek;

import android.os.Bundle;
import android.widget.Button;
import android.widget.TextView;

import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {

    private int liczbaPolubien = 0;
    private TextView napisPolubienia;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        napisPolubienia = findViewById(R.id.napisPolubienia);
        Button przyciskPolub = findViewById(R.id.przyciskPolub);
        Button przyciskUsun = findViewById(R.id.przyciskUsun);

        przyciskPolub.setOnClickListener(v -> {
            liczbaPolubien++;
            pokazPolubienia();
        });

        przyciskUsun.setOnClickListener(v -> {
            if (liczbaPolubien > 0) {
                liczbaPolubien--;
            }
            pokazPolubienia();
        });
    }

    private void pokazPolubienia() {
        napisPolubienia.setText(liczbaPolubien + " polubień");
    }
}
