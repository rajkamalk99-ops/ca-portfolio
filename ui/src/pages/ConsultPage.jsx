import { PageHero } from '../components/ui/PageHero.jsx';
import { BookingForm } from '../components/BookingForm.jsx';

export function ConsultPage({ preselect }) {
  return (
    <>
      <PageHero
        crumb="Book Consultation"
        title="Book a Consultation"
        tag="Select the consultation type that best matches your case, share a few details, and we'll confirm your appointment."
      />
      <div className="container section" style={{ paddingTop: 44 }}>
        <BookingForm initialType={preselect} />
      </div>
    </>
  );
}
