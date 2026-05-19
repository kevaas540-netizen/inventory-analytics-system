import { Fragment } from "react";

const days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
const hours = Array.from({ length: 13 }, (_, index) => index + 9);

export default function Heatmap({ data }) {
  const maxUnits = Math.max(...data.map((item) => item.units), 1);
  const lookup = new Map(data.map((item) => [`${item.day}-${item.hour}`, item.units]));

  function intensity(units) {
    const opacity = 0.12 + (units / maxUnits) * 0.82;
    return { backgroundColor: `rgba(37, 99, 235, ${opacity})` };
  }

  return (
    <section className="rounded-lg border border-slate-200 bg-white p-4 shadow-sm">
      <h2 className="mb-4 text-lg font-bold">Horas pico de ventas</h2>
      <div className="overflow-x-auto">
        <div className="grid min-w-[760px] gap-1" style={{ gridTemplateColumns: `80px repeat(${hours.length}, 1fr)` }}>
          <div></div>
          {hours.map((hour) => <div key={hour} className="text-center text-xs text-slate-500">{hour}:00</div>)}
          {days.map((day) => (
            <Fragment key={day}>
              <div key={`${day}-label`} className="py-2 text-sm font-semibold text-slate-600">{day}</div>
              {hours.map((hour) => {
                const units = lookup.get(`${day}-${hour}`) || 0;
                return (
                  <div
                    key={`${day}-${hour}`}
                    title={`${day} ${hour}:00 - ${units} unidades`}
                    className="h-8 rounded"
                    style={intensity(units)}
                  />
                );
              })}
            </Fragment>
          ))}
        </div>
      </div>
    </section>
  );
}
