import os
import pandas as pd
import cdsapi
import xarray as xr
import matplotlib.pyplot as plt
from django.shortcuts import render

from .models import ClimateData

def climate_list(request):
    data = ClimateData.objects.all()[:50]
    return render(request, "main.html", {"data": data})

def download_climate(request):
    if request.method == "POST":
        year = request.POST.get("year")
        month = request.POST.get("month")
        day = request.POST.get("day")
        time = request.POST.get("time")
        lat = request.POST.get("latitude")
        lon = request.POST.get("longitude")

    if month:
        month_list = month if isinstance(month, list) else month
    else:
        month_list = [f"{m:02d}" for m in range(1, 13)]



        dataset = "reanalysis-era5-land"
        request_params = {
            "variable": ["surface_solar_radiation_downwards"],
            "year": year,
            "month":month_list ,
            "day": [f"{d:02d}" for d in range(1, 21)],
            "time": [f"{h:02d}:00" for h in range(24)],
            "data_format": "netcdf",
            "download_format": "unarchived",
            "area": [float(lat) + 0.25, float(lon) - 0.25,
                     float(lat) - 0.25, float(lon) + 0.25]
        }

        client = cdsapi.Client()

        downloads_dir = os.path.join(
            "C:/Users/shiva/OneDrive/Desktop/Deskproject/Django Folder/",
            "climate_part1/download/"
        )
        os.makedirs(downloads_dir, exist_ok=True)

        tmpfile_path = os.path.join(
            downloads_dir,
            f"climate_data_{year}_{lat}_{lon}.nc"
        )
        client.retrieve(dataset, request_params, tmpfile_path)

        ds = xr.open_dataset(tmpfile_path)

    
        point = ds["ssrd"].sel(latitude=float(lat), longitude=float(lon), method="nearest")      # Select nearest point

       
        monthly_point = point.resample(valid_time="1M").mean()        # Compute monthly mean values

       
        monthly_values = {
            str(pd.to_datetime(str(t)).strftime("%B")): float(val)                            # Convert to dict {month: value}
            for t, val in zip(monthly_point["valid_time"].values, monthly_point.values)
        }

        
        fig, ax = plt.subplots()
        monthly_point.plot(ax=ax)            # Plot monthly values
        ax.set_title("Monthly Mean SSRD")
        ax.set_ylabel("W/m²")


# Save plot into media/plots/
    media_dir = os.path.join("media", "plots")
    os.makedirs(media_dir, exist_ok=True)

    plot_filename = f"plot_{year}_{lat}_{lon}.png"
    plot_path = os.path.join(media_dir, plot_filename)
    plt.savefig(plot_path, bbox_inches="tight")
    plt.close(fig)

    ds.close()

    plot_url = f"/media/plots/{plot_filename}"

    return render(request, "main.html", {
    "monthly_values": monthly_values,
    "file_path": tmpfile_path,
    "plot_url": plot_url
})

    return render(request, "main.html")
