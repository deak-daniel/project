import { useContext, useState, useEffect } from 'react';
import './App.css'
import { Checkbox, TextField } from './components'
import { ClientContext } from './client/client-context';
import type { ClientStateValues, HouseViewModel } from './client';
import { useClient } from './client/use-client';

function App() {
  const [darkMode, setDarkMode] = useState(() => {
    return localStorage.getItem('darkMode') === 'true';
  });
  const client = useContext(ClientContext)
  const data = useClient().data as ClientStateValues[];

  useEffect(() => {
    localStorage.setItem('darkMode', darkMode.toString());
    if (darkMode) {
      document.documentElement.classList.add('dark');
    } else {
      document.documentElement.classList.remove('dark');
    }
  }, [darkMode]);

  function submitData(formData: FormData) {
    const data: HouseViewModel = {
      area: Number.parseInt(formData.get('area')?.toString() ?? '0'),
      bedrooms: Number.parseInt(formData.get('bedroom')?.toString() ?? '0'),
      bathrooms: Number.parseInt(formData.get('bathroom')?.toString() ?? '0'),
      stories: Number.parseInt(formData.get('stories')?.toString() ?? '1'),
      hasMainroad: formData.get('mainroad')?.toString() === 'true' ? true : false,
      hasGuestroom: formData.get('guestroom')?.toString() === 'true' ? true : false,
      hasHotwaterheating: formData.get('hotWaterHeating')?.toString() === 'true' ? true : false,
      hasBasement: formData.get('basement')?.toString() === 'true' ? true : false,
      hasAirconditioning: formData.get('airConditioning')?.toString() === 'true' ? true : false,
      parking: Number.parseInt(formData.get('parkingSpace')?.toString() ?? '0'),
      prefarea: formData.get('prefArea')?.toString() === 'true' ? true : false,
      furnishingStatus: Number.parseInt(formData.get('furnishingStatus')?.toString() ?? '0'),
    };
    client.send(data)
  }

  return (
    <div className={darkMode ? 'dark' : ''}>
      <div className='min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 dark:from-slate-900 dark:to-slate-800 transition-colors duration-200'>
        {/* Header */}
        <header className='bg-white dark:bg-slate-800 shadow-sm border-b border-slate-200 dark:border-slate-700 sticky top-0 z-50'>
          <div className='max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4 flex justify-between items-center'>
            <div className='flex items-center gap-3'>
              <div className='w-10 h-10 bg-gradient-to-br from-blue-500 to-blue-600 rounded-lg flex items-center justify-center'>
                <span className='text-white font-bold text-lg'>🏠</span>
              </div>
              <h1 className='text-2xl font-bold text-slate-900 dark:text-white'>House Price Predictor</h1>
            </div>
            <button
              onClick={() => setDarkMode(!darkMode)}
              className='p-2 rounded-lg bg-slate-200 dark:bg-slate-700 text-slate-600 dark:text-slate-300 hover:bg-slate-300 dark:hover:bg-slate-600 transition-colors'
              aria-label='Toggle dark mode'
            >
              {darkMode ? '☀️' : '🌙'}
            </button>
          </div>
        </header>

        {/* Main Content */}
        <main className='max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8'>
          <div className='grid grid-cols-1 lg:grid-cols-3 gap-8'>
            {/* Form Section */}
            <div className='lg:col-span-1'>
              <div className='bg-white dark:bg-slate-800 rounded-2xl shadow-lg p-8 sticky top-24'>
                <h2 className='text-xl font-bold text-slate-900 dark:text-white mb-6'>Property Details</h2>
                <form action={submitData} className='space-y-4'>
                  <div className='space-y-3'>
                    <TextField title='Area (sq ft)' name='area' fieldType='number' placeholder='e.g., 3000' />
                    <TextField title='Bedrooms' name='bedroom' fieldType='number' placeholder='e.g., 2' />
                    <TextField title='Bathrooms' name='bathroom' fieldType='number' placeholder='e.g., 2' />
                    <TextField title='Stories' name='stories' fieldType='number' placeholder='e.g., 2' />
                    <TextField title='Parking Spaces' name='parkingSpace' fieldType='number' placeholder='e.g., 2' />
                  </div>

                  <div className='border-t border-slate-200 dark:border-slate-700 pt-4'>
                    <h3 className='font-semibold text-slate-900 dark:text-white mb-3'>Amenities</h3>
                    <div className='space-y-2'>
                      <Checkbox title='Main Road Access' name='mainroad' />
                      <Checkbox title='Guest Room' name='guestroom' />
                      <Checkbox title='Basement' name='basement' />
                      <Checkbox title='Hot Water Heating' name='hotWaterHeating' />
                      <Checkbox title='Air Conditioning' name='airConditioning' />
                      <Checkbox title='Preferred Area' name='prefArea' />
                    </div>
                  </div>

                  <div className='border-t border-slate-200 dark:border-slate-700 pt-4'>
                    <label htmlFor='furnishingStatus' className='block text-sm font-medium text-slate-700 dark:text-slate-300 mb-2'>
                      Furnishing Status
                    </label>
                    <select
                      name='furnishingStatus'
                      id='furnishingStatus'
                      className='w-full px-3 py-2 border border-slate-300 dark:border-slate-600 rounded-lg bg-white dark:bg-slate-700 text-slate-900 dark:text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-colors'
                    >
                      <option value={0}>Unfurnished</option>
                      <option value={1}>Furnished</option>
                      <option value={2}>Semi-Furnished</option>
                    </select>
                  </div>

                  <button
                    type='submit'
                    className='w-full mt-6 px-4 py-3 bg-gradient-to-r from-blue-500 to-blue-600 hover:from-blue-600 hover:to-blue-700 text-white font-semibold rounded-lg shadow-md hover:shadow-lg transition-all duration-200 transform hover:scale-105'
                  >
                    Predict Price
                  </button>
                </form>
              </div>
            </div>

            {/* Predictions Section */}
            <div className='lg:col-span-2'>
              <div className='bg-white dark:bg-slate-800 rounded-2xl shadow-lg p-8'>
                <h2 className='text-2xl font-bold text-slate-900 dark:text-white mb-6'>Predictions</h2>

                {data.length === 0 ? (
                  <div className='text-center py-12'>
                    <div className='text-4xl mb-3'>📊</div>
                    <p className='text-slate-600 dark:text-slate-400'>No predictions yet. Fill in the form to get started!</p>
                  </div>
                ) : (
                  <div className='space-y-4'>
                    {data.map((item, index) => (
                      <div
                        key={index}
                        className='bg-gradient-to-r from-slate-50 to-slate-100 dark:from-slate-700 dark:to-slate-600 border border-slate-200 dark:border-slate-500 rounded-xl p-6 hover:shadow-md transition-shadow'
                      >
                        <div className='flex justify-between items-start mb-4'>
                          <div className='flex-1'>
                            {item.house ? (
                              <div className='grid grid-cols-2 gap-3'>
                                <div>
                                  <p className='text-sm text-slate-600 dark:text-slate-400'>Area</p>
                                  <p className='font-semibold text-slate-900 dark:text-white'>{item.house.area} sq ft</p>
                                </div>
                                <div>
                                  <p className='text-sm text-slate-600 dark:text-slate-400'>Bedrooms</p>
                                  <p className='font-semibold text-slate-900 dark:text-white'>{item.house.bedrooms}</p>
                                </div>
                                <div>
                                  <p className='text-sm text-slate-600 dark:text-slate-400'>Bathrooms</p>
                                  <p className='font-semibold text-slate-900 dark:text-white'>{item.house.bathrooms}</p>
                                </div>
                                <div>
                                  <p className='text-sm text-slate-600 dark:text-slate-400'>Stories</p>
                                  <p className='font-semibold text-slate-900 dark:text-white'>{item.house.stories}</p>
                                </div>
                              </div>
                            ) : null}
                          </div>
                          <div className='text-right'>
                            <p className='text-sm text-slate-600 dark:text-slate-400 mb-1'>Predicted Price</p>
                            <p className='text-3xl font-bold text-blue-600 dark:text-blue-400'>
                              ${item.response.prediction.toFixed(0).replace(/\B(?=(\d{3})+(?!\d))/g, ',')}
                            </p>
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            </div>
          </div>
        </main>
      </div>
    </div>
  )
}

export default App
