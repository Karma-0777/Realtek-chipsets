<!DOCTYPE html>
<!-- saved from url=(0038)https://karma-0777.github.io/wifi-map/ -->
<html lang="en"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8">
  
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Wi-Fi Map with Location Button</title>
  <link rel="stylesheet" href="./Wi-Fi Map with Location Button_files/leaflet.css">
  <style>
    html, body { height: 100%; margin: 0; }
    #map { height: 90vh; width: 100%; }
    #controls {
      position: absolute;
      top: 10px;
      left: 10px;
      z-index: 1000;
      background: rgba(255,255,255,0.92);
      padding: 8px;
      border-radius: 6px;
      font-family: Arial, Helvetica, sans-serif;
      font-size: 13px;
    }
    #locateBtn {
      margin-top: 5px;
      padding: 5px 10px;
      cursor: pointer;
    }
  </style>
</head>
<body data-cjcrx="addYes" class="">
  <div id="controls">
    Latitude: <input id="latInput" type="number" step="0.000001" value="36.717284">
    Longitude: <input id="lngInput" type="number" step="0.000001" value="-76.276326">
    <button id="setBtn">Set Default Location</button>
    <button id="locateBtn">Locate Me</button>
  </div>
  <div id="map" class="leaflet-container leaflet-touch leaflet-fade-anim leaflet-grab leaflet-touch-drag leaflet-touch-zoom" tabindex="0" style="position: relative; outline-style: none;"><div class="leaflet-pane leaflet-map-pane" style="transform: translate3d(0px, 0px, 0px);"><div class="leaflet-pane leaflet-tile-pane"><div class="leaflet-layer " style="z-index: 1; opacity: 1;"><div class="leaflet-tile-container leaflet-zoom-animated" style="z-index: 16; transform: translate3d(177px, 173px, 0px) scale(0.25);"></div><div class="leaflet-tile-container leaflet-zoom-animated" style="z-index: 18; transform: translate3d(0px, 0px, 0px) scale(1);"><img alt="" src="./Wi-Fi Map with Location Button_files/1.png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(695px, 145px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/1(1).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(951px, 145px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/2.png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(695px, 401px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/2(1).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(951px, 401px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/0.png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(695px, -111px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/0(1).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(951px, -111px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/1(2).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(439px, 145px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/1(3).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(1207px, 145px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/2(2).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(439px, 401px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/2(3).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(1207px, 401px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/3.png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(695px, 657px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/3(1).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(951px, 657px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/0(2).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(439px, -111px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/0(3).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(1207px, -111px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/3(2).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(439px, 657px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/3(3).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(1207px, 657px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/1(3).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(183px, 145px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/1(2).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(1463px, 145px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/2(3).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(183px, 401px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/2(2).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(1463px, 401px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/0(3).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(183px, -111px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/0(2).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(1463px, -111px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/3(3).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(183px, 657px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/3(2).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(1463px, 657px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/1(1).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(-73px, 145px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/1.png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(1719px, 145px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/2(1).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(-73px, 401px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/2.png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(1719px, 401px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/0(1).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(-73px, -111px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/0.png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(1719px, -111px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/3(1).png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(-73px, 657px, 0px); opacity: 1;"><img alt="" src="./Wi-Fi Map with Location Button_files/3.png" class="leaflet-tile leaflet-tile-loaded" style="width: 256px; height: 256px; transform: translate3d(1719px, 657px, 0px); opacity: 1;"></div></div></div><div class="leaflet-pane leaflet-overlay-pane"><svg pointer-events="none" class="leaflet-zoom-animated" width="2294" height="998" viewBox="-191 -83 2294 998" style="transform: translate3d(-191px, -83px, 0px);"><g></g></svg></div><div class="leaflet-pane leaflet-shadow-pane"></div><div class="leaflet-pane leaflet-marker-pane"></div><div class="leaflet-pane leaflet-tooltip-pane"></div><div class="leaflet-pane leaflet-popup-pane"></div><div class="leaflet-proxy leaflet-zoom-animated" style="transform: translate3d(3.51168e+08px, 526.915px, 0px) scale(2);"></div></div><div class="leaflet-control-container"><div class="leaflet-top leaflet-left"><div class="leaflet-control-zoom leaflet-bar leaflet-control"></div></div><div class="leaflet-top leaflet-right"></div><div class="leaflet-bottom leaflet-left"></div><div class="leaflet-bottom leaflet-right"></div></div></div>

  <script src="./Wi-Fi Map with Location Button_files/leaflet.js.download"></script>
  <script>
    let defaultLat = parseFloat(document.getElementById('latInput').value);
    let defaultLng = parseFloat(document.getElementById('lngInput').value);

    const map = L.map('map').setView([defaultLat, defaultLng], 15);

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: '© OpenStreetMap contributors'
    }).addTo(map);

    const METERS_TO_FEET = 3.280839895;
    const points = [];

    function feetBetween(a, b) {
      const meters = L.latLng(a).distanceTo(L.latLng(b));
      return meters * METERS_TO_FEET;
    }

    function addDistanceLabel(latlng, text) {
      return L.marker(latlng, {
        icon: L.divIcon({
          className: 'distance-label',
          html: text,
          iconSize: [50, 20]
        }),
        interactive: false
      }).addTo(map);
    }

    // Set default location button
    document.getElementById('setBtn').addEventListener('click', () => {
      defaultLat = parseFloat(document.getElementById('latInput').value);
      defaultLng = parseFloat(document.getElementById('lngInput').value);
      map.setView([defaultLat, defaultLng], 15);
    });

    document.getElementById('locateBtn').addEventListener('click', () => {
      map.locate({ setView: true, maxZoom: 18 });
    });

    map.on('locationfound', (e) => {
      L.marker(e.latlng).addTo(map).bindPopup("You are here!").openPopup();
    });

    map.on('locationerror', () => {
      alert("Could not get your location.");
    });

    // Add Wi-Fi points
    map.on('click', (e) => {
      const latlng = e.latlng;
      const marker = L.marker(latlng).addTo(map)
        .bindPopup(`Lat: ${latlng.lat.toFixed(6)}<br>Lng: ${latlng.lng.toFixed(6)}`);
      const rangeFeet = 300;
      const circle = L.circle(latlng, {
        radius: rangeFeet * 0.3048,
        color: 'blue',
        fillOpacity: 0.15
      }).addTo(map);

      let polyline = null;
      let distanceLabel = null;

      if (points.length > 0) {
        const prev = points[points.length - 1].latlng;
        polyline = L.polyline([prev, latlng], { color: 'red' }).addTo(map);
        const distanceFt = feetBetween(prev, latlng);
        const midLat = (prev.lat + latlng.lat) / 2;
        const midLng = (prev.lng + latlng.lng) / 2;
        distanceLabel = addDistanceLabel([midLat, midLng], `${distanceFt.toFixed(2)} ft`);
      }

      const item = { latlng, marker, circle, polylineToPrev: polyline, distanceLabel };
      points.push(item);

      function removePoint() {
        map.removeLayer(marker);
        map.removeLayer(circle);
        if (polyline) map.removeLayer(polyline);
        if (distanceLabel) map.removeLayer(distanceLabel);

        const idx = points.indexOf(item);
        if (idx >= 0) points.splice(idx, 1);

        if (idx < points.length) {
          const next = points[idx];
          if (next.polylineToPrev) {
            map.removeLayer(next.polylineToPrev);
            map.removeLayer(next.distanceLabel);
            next.polylineToPrev = null;
            next.distanceLabel = null;
          }
          if (idx - 1 >= 0) {
            const prev = points[idx - 1].latlng;
            const newPoly = L.polyline([prev, next.latlng], { color: 'red' }).addTo(map);
            const d = feetBetween(prev, next.latlng);
            const midLat = (prev.lat + next.latlng.lat) / 2;
            const midLng = (prev.lng + next.latlng.lng) / 2;
            const newLabel = addDistanceLabel([midLat, midLng], `${d.toFixed(2)} ft`);
            next.polylineToPrev = newPoly;
            next.distanceLabel = newLabel;
          }
        }
      }

      marker.on('click', removePoint);
      circle.on('click', removePoint);
      marker.openPopup();
    });
  </script>


</body></html>